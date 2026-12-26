from django.urls import path
from . import views

urlpatterns = [
    path('', views.expense_list, name='expense_list'),
    path('create-expense', views.create_expense, name='expense_create'),
    path('update-expense/<int:pk>', views.update_expense, name='expense_update'),
    path('delete-expense/<int:pk>', views.delete_expense, name='expense_delete'),

    path('categories', views.category_list, name='expense_category_list'),
    path('create-category', views.create_category, name='expense_category_create'),
    path('update-category/<int:pk>', views.update_category, name='expense_category_update'),
    path('delete-category/<int:pk>', views.delete_category, name='expense_category_delete'),
]