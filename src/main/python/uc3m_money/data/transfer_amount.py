"""MODULE: transfer_amount. Contiene la clase hija de validacion de transfer_amount"""
from uc3m_money.data.attribute import Attribute
from uc3m_money.exception.account_management_exception import AccountManagementException

# pylint: disable=too-few-public-methods
class TransferAmount(Attribute):
    """Clase hija TransferAmount"""
    def __init__(self, value):
        super().__init__()
        self._validation_pattern=""
        self._error_message="Invalid transfer amount"
        self._min_amount = 10
        self._max_amount = 10000
        self._max_decimals = 2
        self._parte_decimal= 1
        self._attr_value=self._validate(value)

    def _validate(self, value: str):
        """metodo para validar transfer_amount"""
        try:
            float_amount = float(value)
        except ValueError as exc:
            raise AccountManagementException(self._error_message) from exc
        number_string = str(float_amount)
        if '.' in number_string:
            decimales = len(number_string.split('.')[self._parte_decimal])
            if decimales > self._max_decimals:
                raise AccountManagementException(self._error_message)
        if float_amount < self._min_amount or float_amount > self._max_amount:
            raise AccountManagementException(self._error_message)
        return value
