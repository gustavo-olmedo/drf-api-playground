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

    # Create / Update / Delete via ViewSet
    def test_create_employee(self):
        payload = {
            "FirstName": "Bruno",
            "LastName": "Costa",
            "TitleName": "QA Engineer",
            "HasPassport": False,
            "Salary": 2800,
            "HireDate": str(date.today()),
            "Notes": "Created via API test",
            "Email": "bruno@example.com",
            "PhoneNumber": "+351910000002",
            "Department": self.dept.id,
            "Country": self.country.id,
        }
        r = self.client.post("/api/viewsetemployees/", payload, format="json")
        self.assertEqual(r.status_code, status.HTTP_201_CREATED, msg=r.content)
        self.assertEqual(r.json().get("Email"), "bruno@example.com")
        self.assertEqual(r.json().get("Department"), self.dept.id)
        self.assertEqual(r.json().get("Country"), self.country.id)

    def test_update_employee(self):
        payload = {
            "FirstName": "Ana",
            "LastName": "Silva",
            "TitleName": "Senior Developer",
            "HasPassport": True,
            "Salary": 4500,
            "HireDate": str(self.employee.HireDate),
            "Notes": "Updated",
            "Email": "ana@example.com",
            "PhoneNumber": "+351910000001",
            "Department": self.dept.id,
            "Country": self.country.id,
        }
        r = self.client.put(
            f"/api/viewsetemployees/{self.employee.id}/", payload, format="json"
        )
        self.assertEqual(r.status_code, status.HTTP_200_OK, msg=r.content)
        self.assertEqual(r.json().get("TitleName"), "Senior Developer")

    def test_delete_employee(self):
        r = self.client.delete(f"/api/viewsetemployees/{self.employee.id}/")
        self.assertEqual(r.status_code, status.HTTP_204_NO_CONTENT)

    # Token endpoint sanity check
    def test_obtain_token(self):
        # Logout first to be sure we're not authenticated
        self.client.credentials()  # clears auth header
        r = self.client.post(
            "/get-api-auth-token/",
            {"username": "tester", "password": "password123"},
            format="json",
        )
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertTrue(r.json().get("token"))
