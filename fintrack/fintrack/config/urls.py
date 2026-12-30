from django.contrib.auth import views as auth
from django.urls import path
from apps.dashboard import views as d
from apps.transactions import views as t
urlpatterns = [
    path("", d.dashboard, name="dashboard"),
    path("register/", d.register, name="register"),
    path("login/", auth.LoginView.as_view(), name="login"),
    path("logout/", auth.LogoutView.as_view(), name="logout"),
    path("transactions/", t.transactions, name="transactions"),
    path("transactions/<int:pk>/edit/", t.transactions, name="edit"),
    path("transactions/<int:pk>/delete/", t.delete, name="delete"),
    path("budgets/", t.budgets, name="budgets"),
    path("export.csv", t.export, name="export"),
    path("api/summary/", d.summary, name="summary"),
]
