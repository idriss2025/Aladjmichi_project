from django.urls import path
from . import views

urlpatterns = [
    # تأكد من وجود الفاصلة (,) في نهاية كل سطر داخل القائمة
    path('home/', views.category_home, name="category_home"),
    path('details/<int:id>/', views.category_details, name="category_details"),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
]