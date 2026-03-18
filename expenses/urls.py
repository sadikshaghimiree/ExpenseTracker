from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ExpenseViewSet, register_user, CustomTokenObtainPairView

router = DefaultRouter()
router.register(r'expenses', ExpenseViewSet, basename='expense')

urlpatterns = [
    path('', include(router.urls)),
    path('register/', register_user, name='register'),
    path('login/', CustomTokenObtainPairView.as_view(), name='login'),
]
