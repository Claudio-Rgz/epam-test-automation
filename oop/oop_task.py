from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional, ClassVar

@dataclass
class Employee(ABC):

    _last_assigned_id: ClassVar[int] = 0

    name: str
    emp_id: Optional[str] = field(init=False, default=None)
    _company: Optional['Company'] = field(init=False, default=None, repr=False)

    def __post_init__(self):
        Employee._last_assigned_id += 1
        self.emp_id = f"E{Employee._last_assigned_id}"

    @property
    def company(self):
        return self._company

    @company.setter
    def company(self, name):
        self._company = name

    def leave_company(self):
        if self._company:
            self._company.fire(self)
        else:
            print(f"{self.name} is not currently employed by any company.")

    @abstractmethod
    def calculate_payment(self):
        pass

@dataclass
class HourlyEmployee(Employee):
    hourly_rate: int

    @property
    def hourly_rate(self):
        return self._hourly_rate

    @hourly_rate.setter
    def hourly_rate(self, rate):
        if rate < 1:
            raise ValueError("Hourly rate be at least 1.")
        self._hourly_rate = rate

    def calculate_payment(self):
        return self._hourly_rate * 40

@dataclass
class SalariedEmployee(Employee):
    salary: int

    @property
    def salary(self):
        return self._salary
    
    @salary.setter
    def salary(self, amount):
        if amount < 1:
            raise ValueError("Salary must be at least 1 dollar.")
        self._salary = amount
    
    def calculate_payment(self):
        return self._salary // 4

class Domain(Enum):
    TECHNOLOGY = "TECHNOLOGY"
    HEALTHCARE = "HEALTHCARE"
    RETAIL = "RETAIL"

@dataclass
class Company():
    name: str
    domain: Domain
    employees: List[Employee] = field(default_factory=list)

    def hire(self, employee: Employee):
        if employee.company is not None:
            print(f"{employee.name} already works for a Company.")
            return
        if employee not in self.employees:
            self.employees.append(employee)
            employee.company = self

    def fire(self, employee: Employee):
        if employee in self.employees:
            self.employees.remove(employee)
            employee.company = None

    def raise_pay(self, employee: Employee, amount: int):
        if employee not in self.employees:
            raise ValueError(f"{employee.name} is not an employee of this Company.")
        if isinstance(employee, SalariedEmployee):
            employee.salary += amount
        elif isinstance(employee, HourlyEmployee):
            employee.hourly_rate += amount
        else:
            raise TypeError("Unsupported employee type for pay raise.")

    def __repr__(self):
        return f"Company({self.name}, {self.domain.name}, Employees: {len(self.employees)})"