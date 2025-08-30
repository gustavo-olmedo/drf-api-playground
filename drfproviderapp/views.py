from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

from drfproviderapp.models import Employee
from drfproviderapp.serializers import EmployeeSerializer


@api_view(["GET"])
def employee_list(request):
    if request.method == "GET":
        employees = Employee.objects.all()
        serializer = EmployeeSerializer(employees, many=True)
        return Response(serializer.data)
