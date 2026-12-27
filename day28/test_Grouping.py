import pytest

class TestClass:

    @pytest.mark.sanity
    def test_LoginByEmail(self):
        print('This is login by email')
        assert 1==1
    @pytest.mark.sanity
    def test_LoginByFacebook(self):
        print('This is login by facebook')
        assert 1==1

    @pytest.mark.sanity
    @pytest.mark.regression
    def test_LoginByTwitter(self):
        print('This is login by twitter')
        assert 1==1

    @pytest.mark.sanity
    @pytest.mark.regression
    def test_signupByEmail(self):
        print('This is sign up by email')
        assert 1==1

    @pytest.mark.regression
    def test_signupByFacebook(self):
        print('This is sign up by facebook')
        assert 1==1

    @pytest.mark.regression
    def test_signupByTwitter(self):
        print('This is sign up by twitter')
        assert 1==1