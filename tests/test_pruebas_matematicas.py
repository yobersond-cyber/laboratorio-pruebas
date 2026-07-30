from app.operations import multiply
def test_comprobar_multiplicacion():
    result = multiply(4, 5)
    assert result == 20