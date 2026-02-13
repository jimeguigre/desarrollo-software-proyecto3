"""MODULE: transfer_type. Contiene la clase hija de validacion de transfer_type"""
from uc3m_money.data.attribute import Attribute

# pylint: disable=too-few-public-methods
class TransferType(Attribute):
    """Clase hija TransferType"""
    def __init__(self, value):
        super().__init__()
        self._validation_pattern=r"(ORDINARY|INMEDIATE|URGENT)"
        self._error_message="Invalid transfer type"
        self._attr_value=self._validate(value)
