import pytest

class TestClass:

    @pytest.mark.parametrize('n1,n2',[(1,1),(2,3),(5,6),(10,10),(20,20)])
    def test_calculations(self,n1,n2):
        assert n1==n2