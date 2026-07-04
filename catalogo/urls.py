from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("registro/", views.register, name="register"),
    path("iniciar-sesion/", LoginView.as_view(template_name="catalogo/login.html"), name="login"),
    path("cerrar-sesion/", LogoutView.as_view(next_page="home"), name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("maquina/nueva/", views.machine_create, name="machine_create"),
    path("maquina/<int:pk>/", views.machine_detail, name="machine_detail"),
    path("maquina/<int:pk>/interes/", views.machine_inquiry, name="machine_inquiry"),
    path("maquina/<int:pk>/editar/", views.machine_update, name="machine_update"),
    path("maquina/<int:pk>/eliminar/", views.machine_delete, name="machine_delete"),
]
