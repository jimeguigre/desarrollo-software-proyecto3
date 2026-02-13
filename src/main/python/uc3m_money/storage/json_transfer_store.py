"""json_transfer_store module"""
from uc3m_money.storage.json_master import JsonMaster
from uc3m_money.exception.account_management_exception import AccountManagementException
from uc3m_money.configuracion.account_management_config import (TRANSFERS_STORE_FILE)

# pylint: disable=too-few-public-methods
# pylint: disable=invalid-name
# pylint: disable=too-many-boolean-expressions
class JsonTransferStore:
    """Clase JsonTransferStore"""
    class __JsonTransferStore(JsonMaster):
        _FILE_PATH = TRANSFERS_STORE_FILE
        _data_list = []

        def __init__(self):
            super().__init__()
            self._error_message = "Duplicated transfer in transfer list"
            self._index_from_iban="from_iban"
            self._index_to_iban="to_iban"
            self._index_transfer_date="transfer_date"
            self._index_transfer_amount="transfer_amount"
            self._index_transfer_concept="transfer_concept"
            self._index_transfer_type="transfer_type"

        def find_transfer_request(self, my_request):
            """Metodo find_transfer_request"""
            for transfer_index in self._data_list:
                if (transfer_index[self._index_from_iban] == my_request.from_iban and
                    transfer_index[self._index_to_iban] == my_request.to_iban and
                    transfer_index[self._index_transfer_date] == my_request.transfer_date and
                    transfer_index[self._index_transfer_amount] == my_request.transfer_amount and
                    transfer_index[self._index_transfer_concept] == my_request.transfer_concept and
                    transfer_index[self._index_transfer_type] == my_request.transfer_type):
                    raise AccountManagementException(self._error_message)

        def add_item(self, item_obj):
            """Metodo add_item"""
            self.load_store()
            self.find_transfer_request(item_obj)
            self._data_list.append(item_obj.to_json())
            self.save_store()

    __instance = None

    def __new__(cls):
        if not cls.__instance:
            cls.__instance = cls.__JsonTransferStore()
        return cls.__instance
