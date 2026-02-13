"""MODULE: iban. Contiene la clase hija de validacion de iban"""
from uc3m_money.data.attribute import Attribute
from uc3m_money.exception.account_management_exception import AccountManagementException

class Iban(Attribute):
    """Clase hija Iban"""
    def __init__(self, value):
        super().__init__()
        self._validation_pattern=r"^ES[0-9]{22}"
        self._error_message="Invalid IBAN format"
        self._error_message_control= "Invalid IBAN control digit"
        self._attr_value=self._validate(value)

    def _validate(self, value: str):
        """metodo para validar iban"""
        super()._validate(value)
        iban = value
        original_code = iban[2:4]
        # replacing the control
        iban = iban[:2] + "00" + iban[4:]
        iban = iban[4:] + iban[:4]
        iban = self.convertir_cadena_numerica(iban)
        int_iban = int(iban)
        modulo = int_iban % 97
        digito_control = 98 - modulo

        if int(original_code) != digito_control:
            raise AccountManagementException(self._error_message_control)

        return value

    @staticmethod
    def convertir_cadena_numerica(iban):
        """Convertir el IBAN en una cadena numérica, reemplazando letras por números"""
        resultado = ""
        for caracter in iban:
            if caracter.isalpha():
                valor_numerico = str(ord(caracter) - 55)
                resultado += valor_numerico
            else:
                resultado += caracter

        return resultado
