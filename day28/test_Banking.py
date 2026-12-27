import pytest

class TestBank:


    @pytest.mark.run(order=2)
    def test_apply_loan(self):
        print('Loan application submitted')
    @pytest.mark.run(order=4)
    def test_verify_document(self):
        print('Documents verified')

    @pytest.mark.run(order=6)
    def test_logout(self):
        print('Customer Logout')

    @pytest.mark.run(order=3)
    def test_upload_documents(self):
        print('Document uploaded')
    @pytest.mark.run(order=5)
    def test_loan_approval(self):
        print('Approval loan approved')
    @pytest.mark.run(order=1)
    def test_login(self):
            print('Customer Login')







