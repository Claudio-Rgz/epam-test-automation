import pytest
from oop_task import Employee, HourlyEmployee, SalariedEmployee, Company, Domain

@pytest.fixture
def setup_data():
    company1 = Company(name="XTechCorp", domain=Domain.TECHNOLOGY)
    company2 = Company(name="SomeHealthInc", domain=Domain.HEALTHCARE)
    emp1 = HourlyEmployee(name="Alice", hourly_rate=25)
    emp2 = HourlyEmployee(name="Charlie", hourly_rate=30)
    emp3 = SalariedEmployee(name="Bob", salary=4000)
    emp4 = SalariedEmployee(name="Diana", salary=5000)
    return company1, company2, emp1, emp2, emp3, emp4

def test_unique_ids(setup_data):
    _, _, emp1, emp2, emp3, emp4 = setup_data
    ids = {emp1.emp_id, emp2.emp_id, emp3.emp_id, emp4.emp_id}
    assert len(ids) == 4

def test_hire_employees(setup_data):
    company1, _, emp1, emp2, _, _ = setup_data
    company1.hire(emp1)
    company1.hire(emp2)
    assert emp1 in company1.employees
    assert emp2 in company1.employees

def test_duplicate_hiring(setup_data):
    company1, _, emp1, _, _, _ = setup_data
    company1.hire(emp1)
    company1.hire(emp1)
    assert company1.employees.count(emp1) == 1

def test_cross_company_hiring(setup_data):
    company1, company2, emp1, _, _, _ = setup_data
    company1.hire(emp1)
    company2.hire(emp1)
    assert emp1 not in company2.employees

def test_fire_employee(setup_data):
    company1, _, _, emp2, _, _ = setup_data
    company1.hire(emp2)
    company1.fire(emp2)
    assert emp2 not in company1.employees

def test_fire_non_employee(setup_data):
    company1, _, _, _, _, emp4 = setup_data
    company1.fire(emp4)
    assert emp4 not in company1.employees

def test_payment_calculation(setup_data):
    _, _, emp1, _, _, emp4 = setup_data
    assert emp1.calculate_payment() == 25 * 40
    assert emp4.calculate_payment() == 5000 // 4

def test_raise_pay(setup_data):
    _, company2, _, _, _, emp4 = setup_data
    company2.hire(emp4)
    company2.raise_pay(emp4, 1000)
    assert emp4.salary == 6000

def test_raise_pay_invalid_employee(setup_data):
    company1, _, _, _, _, emp4 = setup_data
    with pytest.raises(ValueError):
        company1.raise_pay(emp4, 500)

def test_leave_company(setup_data):
    company1, _, emp1, _, _, _ = setup_data
    company1.hire(emp1)
    emp1.leave_company()
    assert emp1 not in company1.employees

def test_repr(setup_data):
    _, company2, _, _, emp3, emp4 = setup_data
    company2.hire(emp3)
    company2.hire(emp4)
    assert repr(company2) == "Company(SomeHealthInc, HEALTHCARE, Employees: 2)"