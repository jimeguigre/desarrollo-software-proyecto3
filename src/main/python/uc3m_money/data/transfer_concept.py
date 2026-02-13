"""MODULE: transfer_concept. Contiene la clase hija de validacion de transfer_concept"""
from uc3m_money.data.attribute import Attribute

# pylint: disable=too-few-public-methods
class TransferConcept(Attribute):
    """Clase hija TransferConcept"""
    def __init__(self, value):
        super().__init__()
        self._validation_pattern=r"^(?=^.{10,30}$)([a-zA-Z]+(\s[a-zA-Z]+)+)$"
        self._error_message="Invalid concept format"
        self._attr_value=self._validate(value)
