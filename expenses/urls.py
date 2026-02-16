from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add/', views.add_expense, name='add_expense'),
    path('category/add/', views.add_category, name='add_category'),
    path('list/', views.list_expenses, name='list_expenses'),
    path('delete/<int:expense_id>/', views.delete_expense, name='delete_expense'),
]

