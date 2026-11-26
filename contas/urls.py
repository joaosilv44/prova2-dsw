from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

app_name = "contas"

urlpatterns = [
    path("/contas/login/", LoginView.as_view(), name="login")
    path("/contas/logout/", LogoutView.as_view(), name="logout")
    path("/contas/cadastro/", views.SignUpView, name="cadastro")
]