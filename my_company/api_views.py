from rest_framework import viewsets
from .models import ContactMessage, Department, Employee, NewsArticle, OfficeBranch
from .serializers import ContactMessageSerializer, DepartmentSerializer, EmployeeSerializer, NewsArticleSerializer, OfficeBranchSerializer


class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.prefetch_related("employees").order_by("id")
    serializer_class = DepartmentSerializer


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.select_related("department").order_by("id")
    serializer_class = EmployeeSerializer


class NewsArticleViewSet(viewsets.ModelViewSet):
    queryset = NewsArticle.objects.order_by("-published_at", "id")
    serializer_class = NewsArticleSerializer


class OfficeBranchViewSet(viewsets.ModelViewSet):
    queryset = OfficeBranch.objects.order_by("id")
    serializer_class = OfficeBranchSerializer


class ContactMessageViewSet(viewsets.ModelViewSet):
    queryset = ContactMessage.objects.order_by("-created_at", "id")
    serializer_class = ContactMessageSerializer