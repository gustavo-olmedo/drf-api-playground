# drfproviderapp/tests/test_endpoints.py
from datetime import date, timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework.authtoken.models import Token

from drfproviderapp.models import Employee, Department, Country


class APIEndpointsTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Seed reference data (match your TitleCase fields)
        cls.dept = Department.objects.create(
            DeptName="Engineering",
            LocationName="Lisbon",
        )
        cls.country = Country.objects.create(CountryName="Portugal")

        cls.employee = Employee.objects.create(
            FirstName="Ana",
            LastName="Silva",
            TitleName="Developer",
            HasPassport=True,
            Salary=3500,
            HireDate=date.today() - timedelta(days=30),
            Notes="Seed employee",
            Email="ana@example.com",
            PhoneNumber="+351910000001",
            Department=cls.dept,
            Country=cls.country,
        )

        # Auth user + token (only TokenAuthentication is enabled in settings)
        cls.user = User.objects.create_user(username="tester", password="password123")
        cls.token = Token.objects.create(user=cls.user)

    def setUp(self):
        self.client = APIClient()
        # Attach token to every request
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.token.key}")
