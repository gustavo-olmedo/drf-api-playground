from django.db import models


class Employee(models.Model):
    FirstName = models.CharField(max_length=30)
    LastName = models.CharField(max_length=30)
    TitleName = models.CharField(max_length=30)
    HasPassport = models.BooleanField()
    Salary = models.IntegerField()
    HireDate = models.DateField()
    Notes = models.CharField(max_length=200)
    Email = models.EmailField(default="", max_length=50)
    PhoneNumber = models.CharField(default="", max_length=20)
    Department = models.ForeignKey(
        "Department", default=0, on_delete=models.CASCADE, related_name="Departments"
    )
    Department = models.ForeignKey(
        "Country", default=0, on_delete=models.CASCADE, related_name="Countries"
    )

    def __str__(self):
        return self.FirstName


class Department(models.Model):
    DeptName = models.CharField(max_length=30)
    LocationName = models.CharField(max_length=30)

    def __str__(self):
        return self.DeptName


class Country(models.Model):
    CountryName = models.CharField(max_length=30)

    def __str__(self):
        return self.CountryName
