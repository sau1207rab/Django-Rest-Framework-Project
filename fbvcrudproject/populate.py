import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','fbvcrudproject.settings')
import django
django.setup()

from apps.models import Employee
from faker import Faker
from random import randint

faker = Faker()

def populate(n):
    for _ in range(n):
        feno = randint(1001, 9999)
        fename = faker.name()
        fesal = randint(10000, 50000)
        feaddr = faker.city()
        Employee.objects.get_or_create(
            eno = feno,
            ename = fename,
            esal = fesal,
            eaddr = feaddr
        )
    print(f"{n} records inserted successfully...")

if __name__ == "__main__":
    n = int(input("Enter number of employees: "))
    populate(n)