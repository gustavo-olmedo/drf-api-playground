"""
URL configuration for drfprovider project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from drfproviderapp import views

from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token

# ViewSets Based Views
router = DefaultRouter()
router.register("api/viewsetemployees", views.EmployeeViewSet)
router.register("api/viewsetdepartments", views.DepartmentViewSet)
router.register("api/viewsetcountries", views.CountryViewSet)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api-auth/", include("rest_framework.urls")),
    # Function Based Views
    path("api/fbvemployees/", views.employee_list),
    path("api/fbvemployees/<int:pk>", views.employee_detail),
    # Class Based Views
    path("api/cbvemployees/", views.EmployeeList.as_view()),
    path("api/cbvemployees/<int:pk>", views.EmployeeDetail.as_view()),
    # Mixins Based Views
    path("api/mbvemployees/", views.EmployeeListMixinTest.as_view()),
    path("api/mbvemployees/<int:pk>", views.EmployeeDetailMixinTest.as_view()),
    # Generic API Based views
    path("api/gbvemployees/", views.EmployeeListGenericTest.as_view()),
    path("api/gbvemployees/<int:pk>", views.EmployeeDetailGenericTest.as_view()),
    # ViewSets Based Views
    path("", include(router.urls)),
    path("get-api-auth-token/", obtain_auth_token, name="api-auth-token"),
]
