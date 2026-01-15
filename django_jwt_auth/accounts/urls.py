from django.urls import path
from .views import RegisterView, LoginView, DashboardView, GoogleLoginView

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('login/', LoginView.as_view()),
    path('google/', GoogleLoginView.as_view()),  # ✅ THIS
    path('dashboard/', DashboardView.as_view()),
]
