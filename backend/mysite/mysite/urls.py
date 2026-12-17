from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from main import views

urlpatterns = [
    path("", views.home, name="home"),
    path("sources/", views.sources, name="sources"),
    path("accounts/signup/", views.signup, name="signup"),
    path("accounts/login/", LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("accounts/logout/", LogoutView.as_view(next_page="home"), name="logout"),
    path("reading-list/toggle/<int:work_id>/", views.toggle_work, name="toggle_work"),
    path("admin/", admin.site.urls),
]
