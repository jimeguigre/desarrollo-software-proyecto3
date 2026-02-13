import unittest
from uc3m_money.storage.json_transfer_store import JsonTransferStore
from uc3m_money.storage.json_deposit_store import JsonDepositStore
from uc3m_money.storage.json_balance_store import JsonBalanceStore
from uc3m_money.account_manager import AccountManager

class TestSingletons(unittest.TestCase):
    """Test de Singleton"""

    def test_json_transfer_store_singleton(self):
        """JsonTransferStore sigue el patrón Singleton"""
        instance1 = JsonTransferStore()
        instance2 = JsonTransferStore()

        self.assertEqual(instance1, instance2)

    def test_json_deposit_store_singleton(self):
        """JsonDepositStore sigue el patrón Singleton"""
        instance1 = JsonDepositStore()
        instance2 = JsonDepositStore()

        self.assertEqual(instance1, instance2)

    def test_json_balance_store_singleton(self):
        """JsonBalanceStore sigue el patrón Singleton"""
        instance1 = JsonBalanceStore()
        instance2 = JsonBalanceStore()

        self.assertEqual(instance1, instance2)

    def test_account_manager_singleton(self):
        """AccountManager sigue el patrón Singleton"""
        instance1 = AccountManager()
        instance2 = AccountManager()

        self.assertEqual(instance1, instance2)

if __name__ == '__main__':
    unittest.main()
