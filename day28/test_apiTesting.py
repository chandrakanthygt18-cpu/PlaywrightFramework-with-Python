import pytest

class TestApiTesting:
    @pytest.mark.third
    def test_update_user(self):
        print('User updated using PUT')
    @pytest.mark.fourth
    def test_delete_user(self):
        print('User deleted using DELETE')
    @pytest.mark.first
    def test_create_user(self):
        print('User created using Post')
    @pytest.mark.second
    def test_get_user(self):
        print('User retrieved using GET')



