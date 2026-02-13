"""MODULE: transfer_date. Contiene la clase hija de validacion de transfer_date"""
from datetime import datetime, timezone
from uc3m_money.data.attribute import Attribute
from uc3m_money.exception.account_management_exception import AccountManagementException

# pylint: disable=too-many-instance-attributes
# pylint: disable=too-few-public-methods
class TransferDate(Attribute):
    """Clase hija TransferDate"""
    def __init__(self, value):
        super().__init__()
        self._validation_pattern=r"^(([0-2]\d|3[0-1])\/(0\d|1[0-2])\/\d\d\d\d)$"
        self._error_message="Invalid date format"
        self._error_message_date = "Transfer date must be today or later."
        self._error_message_year= "Invalid date format"
        self._format="%d/%m/%Y"
        self._minyear=2025
        self._maxyear=2050
        self._attr_value=self._validate(value)

    def _validate(self, value: str):
        """metodo para validar transfer_date"""
        super()._validate(value)
        try:
            my_date = datetime.strptime(value, self._format).date()
        except ValueError as ex:
            raise AccountManagementException(self._error_message) from ex

        if my_date < datetime.now(timezone.utc).date():
            raise AccountManagementException(self._error_message_date)

        if my_date.year < self._minyear or my_date.year > self._maxyear:
            raise AccountManagementException(self._error_message_year)
        return value
