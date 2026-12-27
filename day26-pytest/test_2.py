import pytest

class TestClass:

    @pytest.fixture
    def setUp(self):
        print('Launching Browser ........')
        print('Open Application..........')
    def test_login(self,setUp):
        print('this is a login test')

    def test_Search(self,setUp):
        print('this is a search test')

    def test_AdvancedSearch(self,setUp):   # skipping method
        print('this is a advanced search test')