from employee import Employee

def test_give_default_raise():
    employee = Employee("Tracey", "Warner", 70000)
    employee.give_raise()
    assert employee.annual_salary == 75000

def test_give_custom_raise():
    employee = Employee("Tracey", "Warner", 70000)
    employee.give_raise(12000)
    assert employee.annual_salary == 82000
