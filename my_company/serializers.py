from rest_framework import serializers
from .models import ContactMessage, Department, Employee, NewsArticle, OfficeBranch


class DepartmentSerializer(serializers.ModelSerializer):
    employees_count = serializers.IntegerField(source="employees.count", read_only=True)

    class Meta:
        model = Department
        fields = ["id", "name", "code", "headcount_target", "is_active", "employees_count"]


class EmployeeSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(source="department.name", read_only=True, default=None)

    class Meta:
        model = Employee
        fields = ["id", "full_name", "role", "group", "department", "department_name", "bio"]


class NewsArticleSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsArticle
        fields = ["id", "title", "category", "published_at", "pic_link", "is_featured", "summary"]


class OfficeBranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = OfficeBranch
        fields = ["id", "country_code", "city", "address", "phone", "is_open"]


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = "__all__"