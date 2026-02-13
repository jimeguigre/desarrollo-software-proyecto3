"""account_manager module"""
from uc3m_money.account_balance import AccountBalance
from uc3m_money.storage.json_deposit_store import JsonDepositStore
from uc3m_money.storage.json_balance_store import JsonBalanceStore
from uc3m_money.storage.json_transfer_store import JsonTransferStore
from uc3m_money.transfer_request import TransferRequest
from uc3m_money.account_deposit import AccountDeposit

# pylint: disable=no-member
# pylint: disable=invalid-name
# pylint: disable=too-few-public-methods
class AccountManager:
    """Class for providing the methods for managing the orders"""
    class __AccountManager:
        def __init__(self):
            pass

        #pylint: disable=too-many-arguments
        def transfer_request(self, from_iban: str,
                             to_iban: str,
                             concept: str,
                             transfer_type: str,
                             date: str,
                             amount: float)->str:
            """first method: receives transfer info and
            stores it into a file"""
            my_request = TransferRequest(from_iban=from_iban,
                                         to_iban=to_iban,
                                         transfer_concept=concept,
                                         transfer_type=transfer_type,
                                         transfer_date=date,
                                         transfer_amount=amount)

            my_transfer_store = JsonTransferStore()
            my_transfer_store.add_item(my_request)
            return my_request.transfer_code

        def deposit_into_account(self, input_file:str)->str:
            """manages the deposits received for accounts"""
            deposit_objeto = AccountDeposit.account_deposit_from_file(input_file)
            my_deposit_store = JsonDepositStore()
            my_deposit_store.add_item(deposit_objeto)
            return deposit_objeto.deposit_signature

        def calculate_balance(self, iban:str)->bool:
            """calculate the balance for a given iban"""
            my_object_balance= AccountBalance(iban)
            my_balance_store = JsonBalanceStore()
            my_balance_store.add_item(my_object_balance)
            return True

    __instance=None
    def __new__(cls):
        if not cls.__instance:
            cls.__instance = cls.__AccountManager()
        return cls.__instance
