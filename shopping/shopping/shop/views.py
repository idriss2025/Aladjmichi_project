from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib import messages  # السطر الذي كان ناقصاً
from category.models import Category, SubCategory
from .models import Product

# دالة إضافة المنتج للسلة (المصححة والكاملة)
@require_POST
def sepet_ekle(request, product_id):
    cart = request.session.get('cart', {})
    
    # جلب البيانات من SubCategory أو Category
    try:
        item = SubCategory.objects.get(id=product_id)
        name = item.category_name
        price = float(item.price) if hasattr(item, 'price') else 0.0
        image = item.category_image.url if item.category_image else ''
    except SubCategory.DoesNotExist:
        item = get_object_or_404(Category, id=product_id)
        name = item.category_name
        price = 0.0
        image = item.category_image.url if item.category_image else ''

    quantity = int(request.POST.get('quantity', 1))
    item_id_str = str(product_id)

    # التأكد من عدم وجود بيانات قديمة خاطئة في السلة (الحل لمشكلة TypeError)
    if item_id_str in cart:
        if not isinstance(cart[item_id_str], dict):
            cart[item_id_str] = {'name': name, 'price': price, 'quantity': quantity, 'image': image}
        else:
            cart[item_id_str]['quantity'] += quantity
    else:
        cart[item_id_str] = {'name': name, 'price': price, 'quantity': quantity, 'image': image}

    request.session['cart'] = cart
    request.session.modified = True

    # الآن سيعمل هذا السطر بدون أخطاء
    messages.success(request, f"{name} sepete eklendi.")
    
    return redirect(request.META.get('HTTP_REFERER', 'home'))

# باقي الدوال (home, kategori, cart) تبقى كما هي...
def home(request):
    categories = Category.objects.all()
    return render(request, "home.html", {"categories": categories})

def kategori(request):
    categories = Category.objects.all()
    return render(request, "kategori.html", {"categories": categories})

def cart(request):
    cart = request.session.get('cart', {})
    total_price = sum(item['price'] * item['quantity'] for item in cart.values() if isinstance(item, dict))
    return render(request, 'cart.html', {'cart': cart, 'total_price': total_price})

    
def cart(request):
    cart = request.session.get('cart', {})
    total_price = 0
    # حساب السعر الإجمالي للمنتجات الصحيحة فقط
    for item in cart.values():
        if isinstance(item, dict):
            total_price += float(item.get('price', 0)) * int(item.get('quantity', 0))
            
    return render(request, 'cart.html', {
        'cart': cart,
        'total_price': total_price
    })