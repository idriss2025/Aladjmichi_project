from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('kategori/', views.kategori, name='kategori'),
    path('sepet/ekle/<int:product_id>/', views.sepet_ekle, name='sepet_ekle'),
   path('cart/', views.cart, name='cart'),

]
