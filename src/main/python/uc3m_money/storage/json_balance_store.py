"""json_balance_store module"""
from uc3m_money.storage.json_master import JsonMaster
from uc3m_money.configuracion.account_management_config import (BALANCES_STORE_FILE)

# pylint: disable=too-few-public-methods
# pylint: disable=invalid-name
class JsonBalanceStore:
    """Clase JsonBalanceStore"""
    class __JsonBalanceStore(JsonMaster):
        _FILE_PATH = BALANCES_STORE_FILE
        _data_list = []

        def __init__(self):
            pass

    __instance = None
    def __new__(cls):
        if not cls.__instance:
            cls.__instance = cls.__JsonBalanceStore()
        return cls.__instance
