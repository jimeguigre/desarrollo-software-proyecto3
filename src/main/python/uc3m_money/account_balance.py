"""account_balance module"""
import json
from datetime import datetime, timezone
from uc3m_money.data.iban import Iban
from uc3m_money.exception.account_management_exception import AccountManagementException
from uc3m_money.configuracion.account_management_config import (TRANSACTIONS_STORE_FILE)

# pylint: disable=too-many-instance-attributes
class AccountBalance():
    """Clase AccountBalance"""
    def __init__(self, iban:str):
        self.__balance=0
        self.__iban= Iban(iban).value
        self._timestamp= datetime.timestamp(datetime.now(timezone.utc))
        self.__transactions_list=[]
        self._error_message1 = "Wrong file  or file path"
        self._error_message2 = "JSON Decode Error - Wrong JSON Format"
        self._error_message3 = "IBAN not found"
        self._index_iban_list= "IBAN"
        self._index_amount_list= "amount"
        self.read_transactions_file()
        self.calculate_balance_from_list(self.__iban, self.__transactions_list)

    def calculate_balance_from_list(self, iban, transactions_list):
        """Metodo que calcula el balance de un iban en la lista y devuelve el total"""
        iban_found = False
        self.__balance = 0
        for transaction in transactions_list:
            if transaction[self._index_iban_list] == iban:
                self.__balance += float(transaction[self._index_amount_list])
                iban_found = True
        if not iban_found:
            raise AccountManagementException(self._error_message3)
        return self.__balance

    def to_json(self):
        """returns the object data in json format"""
        return {"IBAN": self.__iban,
                        "time": self._timestamp,
                        "BALANCE": self.__balance}

    def read_transactions_file(self):
        """loads the content of the transactions file
        and returns a list"""
        try:
            with open(TRANSACTIONS_STORE_FILE, "r", encoding="utf-8", newline="") as file:
                self.__transactions_list = json.load(file)
        except FileNotFoundError as ex:
            raise AccountManagementException(self._error_message1) from ex
        except json.JSONDecodeError as ex:
            raise AccountManagementException(self._error_message2) from ex
        return self.__transactions_list
