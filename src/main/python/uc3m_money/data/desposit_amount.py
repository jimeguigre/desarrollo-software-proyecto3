"""MODULE: deposit_amount. Contiene la clase hija de validacion de deposit_amount"""
from uc3m_money.data.attribute import Attribute
from uc3m_money.exception.account_management_exception import AccountManagementException

# pylint: disable=too-few-public-methods
class DepositAmount(Attribute):
    """Clase hija DepositAmount"""
    def __init__(self, value):
        super().__init__()
        self._validation_pattern=r"^EUR [0-9]{4}\.[0-9]{2}"
        self._error_message="Error - Invalid deposit amount"
        self._error_message_cero = "Error - Deposit must be greater than 0"
        self._attr_value= self._validate(value)

    def _validate(self, value: str):
        """metodo para validar desposit amount"""
        super()._validate(value)
        deposit_amount_float = float(value[4:])
        if deposit_amount_float == 0:
            raise AccountManagementException(self._error_message_cero)
        return deposit_amount_float
