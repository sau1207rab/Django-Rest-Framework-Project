import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ORM_PROJECT_01.settings')
import django
django.setup()

from apps.models import Employee
from faker import Faker
import random

faker = Faker()

def populate(n):
    for i in range(n):
        feno = random.randint(1001,9999)
        fename = faker.name()
        fesal = random.randint(10000,20000)
        feaddr = faker.city()
        Employee.objects.get_or_create(
            eno = feno,
            ename = fename,
            esal = fesal,
            eaddr = feaddr
        )

n = int(input("Enter number of employees: "))
populate(n)
print(f"{n} records inserted successfully...")