from app.invoice import (
    calculate_subtotal,
    calculate_tax,
    calculate_invoice_total,
)


def test_calculate_subtotal():
    assert calculate_subtotal(10.0, 5) == 50.0


def test_calculate_tax():
    assert calculate_tax(100.0, 15.0) == 15.0


def test_calculate_invoice_total():
    assert calculate_invoice_total(100.0, 2, 10.0) == 220.0