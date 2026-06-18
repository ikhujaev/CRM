from .views import *
from django.urls import path
urlpatterns = [
    path('add_payment/<int:student_id>/', add_payment, name='add_payment'),
    path('payment_list/<int:student_id>/',payments_list,name='payment_list'),
    path('delete_payment/<int:payment_id>',delete_payment,name='delete_payment'),
]