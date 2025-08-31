# drfproviderapp/tests/test_endpoints.py
from datetime import date, timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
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

    # Function Based Views (FBV)
    def test_fbv_employee_list(self):
        r = self.client.get("/api/fbvemployees/")
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertIsInstance(r.json(), list)

    def test_fbv_employee_detail(self):
        r = self.client.get(f"/api/fbvemployees/{self.employee.id}")
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertEqual(r.json().get("id"), self.employee.id)

    # Class Based Views (APIView)
    def test_cbv_employee_list(self):
        r = self.client.get("/api/cbvemployees/")
        self.assertEqual(r.status_code, status.HTTP_200_OK)

    def test_cbv_employee_detail(self):
        r = self.client.get(f"/api/cbvemployees/{self.employee.id}")
        self.assertEqual(r.status_code, status.HTTP_200_OK)

    # Mixins Based Views
    def test_mixin_employee_list(self):
        r = self.client.get("/api/mbvemployees/")
        self.assertEqual(r.status_code, status.HTTP_200_OK)

    def test_mixin_employee_detail(self):
        r = self.client.get(f"/api/mbvemployees/{self.employee.id}")
        self.assertEqual(r.status_code, status.HTTP_200_OK)

    # Generic API Views
    def test_generic_employee_list(self):
        r = self.client.get("/api/gbvemployees/")
        self.assertEqual(r.status_code, status.HTTP_200_OK)

    def test_generic_employee_detail(self):
        r = self.client.get(f"/api/gbvemployees/{self.employee.id}")
        self.assertEqual(r.status_code, status.HTTP_200_OK)

    # ViewSets (router)
    def test_viewset_employee_list(self):
        r = self.client.get("/api/viewsetemployees/")
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        body = r.json()
        # Works with or without pagination
        self.assertTrue(isinstance(body, list) or "results" in body)

    def test_viewset_employee_retrieve(self):
        r = self.client.get(f"/api/viewsetemployees/{self.employee.id}/")
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertEqual(r.json().get("id"), self.employee.id)

    def test_viewset_department_list(self):
        r = self.client.get("/api/viewsetdepartments/")
        self.assertEqual(r.status_code, status.HTTP_200_OK)

    def test_viewset_country_list(self):
        r = self.client.get("/api/viewsetcountries/")
        self.assertEqual(r.status_code, status.HTTP_200_OK)
