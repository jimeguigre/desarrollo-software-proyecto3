"""json_master module"""
import json
from uc3m_money.exception.account_management_exception import AccountManagementException

class JsonMaster:
    """Clase JsonMaster"""
    _FILE_PATH=""
    _data_list=[]
    __ERROR_FILE = "Wrong file  or file path"
    __ERROR_DECODE = "JSON Decode Error - Wrong JSON Format"
    def __init__(self):
        pass

    def load_store(self):
        """Metodo load_store"""
        try:
            with open(self._FILE_PATH, "r", encoding="utf-8", newline="") as file:
                self._data_list = json.load(file)
        except FileNotFoundError:
            self._data_list = []
        except json.JSONDecodeError as ex:
            raise AccountManagementException(self.__ERROR_DECODE) from ex
        return self._data_list

    def save_store(self):
        """Metodo save_store"""
        try:
            with open(self._FILE_PATH, "w", encoding="utf-8", newline="") as file:
                json.dump(self._data_list, file, indent=2)
        except FileNotFoundError as ex:
            raise AccountManagementException(self.__ERROR_FILE) from ex
        except json.JSONDecodeError as ex:
            raise AccountManagementException(self.__ERROR_DECODE) from ex

    def add_item(self, item_obj):
        """Metodo add_item"""
        self.load_store()
        self._data_list.append(item_obj.to_json())
        self.save_store()
