import pytest
from employee import Employee

@pytest.fixture
def employee():
    """Create a default Employee instance for testing."""
    return Employee("Tracey", "Warner", 70000)

def test_give_default_raise(employee):
    employee.give_raise()
    assert employee.annual_salary == 75000

def test_give_custom_raise(employee):
    employee.give_raise(12000)
    assert employee.annual_salary == 82000