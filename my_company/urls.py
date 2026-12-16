from django.conf import settings
from django.urls import include, path, re_path
from django.views.static import serve
from rest_framework.routers import DefaultRouter
from . import api_views, views

router = DefaultRouter()

router.register(r'departments', api_views.DepartmentViewSet, basename='api-department')
router.register(r'employees', api_views.EmployeeViewSet, basename='api-employees')
router.register(r'news', api_views.NewsArticleViewSet, basename='api-news')
router.register(r'branches', api_views.OfficeBranchViewSet, basename='api-branches')
router.register(r'messages', api_views.ContactMessageViewSet, basename='api-messages')
urlpatterns = [
    path('api/v1/', include(router.urls)),
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('admin/', views.admin, name='admin'),
    path('news/', views.news, name='news'),
    path('management/', views.management, name='management'),
    path('about/', views.about, name='about'),
    path('contacts/', views.contacts, name='contacts'),

    path('contacts/united-states', views.contacts_us, name='contacts-us'),
    path('contacts/canada', views.contacts_ca, name='contacts-ca'),
    path('contacts/australia', views.contacts_au, name='contacts-au'),

    path('contact/', views.contacts, name='contact-alt'),

    path('news/<path:_>/', views.news, name='news-catchall'),
    path('management/<path:_>/', views.management, name='mgmt-catchall'),
    path('about/<path:_>/', views.about, name='about-catchall'),
    path('contacts/<path:_>/', views.contacts, name='contacts-catchall'),
    path('contact/<path:_>/', views.contacts, name='contact-alt-catchall'),
]

handler404 = 'my_company.views.error_404_view'