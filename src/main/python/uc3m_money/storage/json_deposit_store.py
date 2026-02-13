"""json_deposit_store module"""
from uc3m_money.storage.json_master import JsonMaster
from uc3m_money.configuracion.account_management_config import (DEPOSITS_STORE_FILE)

# pylint: disable=too-few-public-methods
# pylint: disable=invalid-name
class JsonDepositStore:
    """Clase JsonDepositStore"""
    class __JsonDepositStore(JsonMaster):
        _FILE_PATH = DEPOSITS_STORE_FILE
        _data_list = []

        def __init__(self):
            pass

    __instance = None
    def __new__(cls):
        if not cls.__instance:
            cls.__instance = cls.__JsonDepositStore()
        return cls.__instance
