from drfproviderapp.models import Employee, Department, Country
from rest_framework import serializers


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = "__all__"


class DepartmentSerializer(serializers.ModelSerializer):
    employees = EmployeeSerializer(
        read_only=True, many=True, source="Departments"
    )  # source should be same as related name in models

    class Meta:
        model = Department
        fields = "__all__"


class CountrySerializer(serializers.ModelSerializer):
    employees = EmployeeSerializer(
        read_only=True, many=True, source="Countries"
    )  # source should be same as related name in models

    class Meta:
        model = Country
        fields = "__all__"
