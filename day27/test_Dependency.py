import pytest

class TestClass:

    @pytest.mark.dependency()
    def test_openApp(self):
        assert False
    @pytest.mark.dependency(depends=["TestClass::test_openApp"])
    def test_Login(self):
        assert True
    @pytest.mark.dependency(depends=["TestClass::test_Login"])
    def test_Search(self):
        assert True
    def test_advSearch(self):
        assert True

    def test_logout(self):
        assert True