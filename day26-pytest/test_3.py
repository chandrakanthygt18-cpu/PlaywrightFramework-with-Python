import pytest

class TestClass:

    @pytest.fixture
    def setup(self):
        print("Launching browser")
        yield
        print("Closer browser")


    def test_login(self, setup):
        print('This is Login test')

    def test_Search(self, setup):
        print('This is Search test')

    def test_AdvancedSearch(self):
        print('This is Advanced Search test')