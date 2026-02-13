"""account_deposit module"""
import hashlib
import json
from datetime import datetime, timezone
from uc3m_money.exception.account_management_exception import AccountManagementException
from uc3m_money.data.iban import Iban
from uc3m_money.data.desposit_amount import DepositAmount

class AccountDeposit():
    """Class representing the information required for shipping of an order"""
    _error_file_not_found = "Error: file input not found"
    _error_json_decode = "JSON Decode Error - Wrong JSON Format"
    _error_key_error = "Error - Invalid Key in JSON"
    _index_deposit_iban="IBAN"
    _index_deposit_amount="AMOUNT"

    def __init__(self,
                 to_iban: str,
                 deposit_amount: float):
        self.__alg = "SHA-256"
        self.__type = "DEPOSIT"
        self.__to_iban = Iban(to_iban).value
        self.__deposit_amount = deposit_amount
        justnow = datetime.now(timezone.utc)
        self.__deposit_date = datetime.timestamp(justnow)

    @classmethod
    def account_deposit_from_file(cls, input_file):
        """Classmethod account_deposit_from_file"""
        deposit_amount, deposit_iban = cls.read_input_file(input_file)

        deposit_amount_float = DepositAmount(deposit_amount).value

        return cls(to_iban=deposit_iban, deposit_amount=deposit_amount_float)

    @staticmethod
    def read_input_file(input_file):
        """Metodo que lee el archivo y devuelve el iban y amount"""
        try:
            with open(input_file, "r", encoding="utf-8", newline="") as file:
                input_deposits = json.load(file)
        except FileNotFoundError as ex:
            raise AccountManagementException(AccountDeposit._error_file_not_found) from ex
        except json.JSONDecodeError as ex:
            raise AccountManagementException(AccountDeposit._error_json_decode) from ex
        # comprobar valores del fichero
        try:
            deposit_iban = input_deposits[AccountDeposit._index_deposit_iban]
            deposit_amount = input_deposits[AccountDeposit._index_deposit_amount]
        except KeyError as e:
            raise AccountManagementException(AccountDeposit._error_key_error) from e
        return deposit_amount, deposit_iban

    def to_json(self):
        """returns the object data in json format"""
        return {"alg": self.__alg,
                "type": self.__type,
                "to_iban": self.__to_iban,
                "deposit_amount": self.__deposit_amount,
                "deposit_date": self.__deposit_date,
                "deposit_signature": self.deposit_signature}

    def __signature_string(self):
        """Composes the string to be used for generating the key for the date"""
        return "{alg:" + str(self.__alg) +",typ:" + str(self.__type) +",iban:" + \
               str(self.__to_iban) + ",amount:" + str(self.__deposit_amount) + \
               ",deposit_date:" + str(self.__deposit_date) + "}"

    @property
    def to_iban(self):
        """Property that represents the product_id of the patient"""
        return self.__to_iban
    @to_iban.setter
    def to_iban(self, value):
        self.__to_iban = Iban(value).value

    @property
    def deposit_amount(self):
        """Property that represents the order_id"""
        return self.__deposit_amount
    @deposit_amount.setter
    def deposit_amount(self, value):
        self.__deposit_amount = DepositAmount(value).value

    @property
    def deposit_date(self):
        """Property that represents the phone number of the client"""
        return self.__deposit_date
    @deposit_date.setter
    def deposit_date( self, value ):
        self.__deposit_date = value

    @property
    def deposit_signature( self ):
        """Returns the sha256 signature of the date"""
        return hashlib.sha256(self.__signature_string().encode()).hexdigest()
