"""MODULE: attribute. Contiene la clase padre de validaciones de atributos"""
import re
from uc3m_money.exception.account_management_exception import AccountManagementException

# pylint: disable=too-few-public-methods
class Attribute:
    """Clase Attribute"""
    def __init__(self):
        self._validation_pattern=""
        self._error_message=""
        self._attr_value=""

    def _validate(self, value):
        """Metodo para validar regex los atributos"""
        my_regex = re.compile(self._validation_pattern)
        resultado = my_regex.fullmatch(value)
        if not resultado:
            raise AccountManagementException(self._error_message)
        return value

    @property
    def value(self):
        """Metodo getter para obtener el valor del atributo"""
        return self._attr_value

    @value.setter
    def value(self, value):
        self._attr_value=value
