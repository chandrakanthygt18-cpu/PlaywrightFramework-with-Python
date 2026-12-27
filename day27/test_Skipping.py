import pytest

class TestClass:
    def test_LoginByEmail(self):
        print('This is Login by email')
        assert 1==1
    @pytest.mark.skip
    def test_LoginByFacebook(self):
        print('This is Login by facebook')

    @pytest.mark.skip
    def test_LoginByTwitter(self):
        print('This is Login by twitter')
        assert 1==1

    @pytest.mark.skip
    def test_SignUpByEmail(self):
        print('This is SignUp by Email test')
        assert 1==1
    def test_SignUpByFacebook(self):
        print('This is SignUp by facebook')
        assert 1==1

    def test_SignUpByTwitter(self):
        print('This is SignUp by twitter')
        assert 1==1