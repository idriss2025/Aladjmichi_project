from django.shortcuts import render, redirect, get_object_or_404
from .models import Category
from django.contrib import messages
from django.utils.text import slugify

# دالة إضافة المنتجات للسلة
def add_to_cart(request, product_id):
    if request.method == "POST":
        cart = request.session.get('cart', {})
        
        try:
            quantity = int(request.POST.get('quantity', 1))
        except (ValueError, TypeError):
            quantity = 1
        
        product_id_str = str(product_id)
        
        # التأكد أن القيمة الموجودة مسبقاً هي رقم وليست قاموساً لتجنب الـ TypeError
        if product_id_str in cart and isinstance(cart[product_id_str], int):
            cart[product_id_str] += quantity
        else:
            cart[product_id_str] = quantity
    
        request.session['cart'] = cart
        request.session.modified = True
        return redirect(request.META.get('HTTP_REFERER', '/'))
    return redirect('/')

# صفحة عرض وإضافة الأقسام
def category_home(request):
    if request.method == "POST":
        category_name = request.POST.get('category_name')
        file = request.FILES.get('file')
        
        if not category_name:
            messages.warning(request, "Lütfen kategori adını yazınız")
            return redirect('category')

        if file is None:
            messages.warning(request, "Lütfen dosya seç")
            return redirect('category')

        Category.objects.create(
            category_name=category_name,
            category_slug=slugify(category_name),
            category_image=file
        )
        return redirect('category')
        
    category_list = Category.objects.all()
    return render(request, "category_home.html", {
        "category_list": category_list
    })

# دالة تفاصيل القسم - (تم إصلاح خطأ الـ int() dict هنا)
def category_details(request, id):
    category = get_object_or_404(Category, id=id)
    
    # جلب المنتجات بأمان
    try:
        products = category.product_set.all()
    except AttributeError:
        try:
            products = category.subcategory_set.all()
        except AttributeError:
            products = []

    # --- إصلاح الخطأ: حساب العداد بأمان شديد ---
    cart = request.session.get('cart', {})
    cart_count = 0
    
    if isinstance(cart, dict):
        for value in cart.values():
            try:
                # نجمع القيمة فقط إذا كانت رقماً أو نصاً يمكن تحويله لرقم
                if isinstance(value, (int, str)):
                    cart_count += int(value)
                elif isinstance(value, dict):
                    # إذا كانت القيمة قاموساً بطريقة ما، نحاول جلب الكمية منه
                    cart_count += int(value.get('quantity', 0))
            except (ValueError, TypeError):
                continue # إذا فشل التحويل نتجاهل هذه القيمة ولا نعطل الموقع
    
    return render(request, "category_detail.html", {
        "category": category,
        "products": products,
        "cart_count": cart_count
    })

# دالة تحديث القسم
def category_update(request, id):
    category = get_object_or_404(Category, id=id)
    if request.method == "POST":
        gelen_category_name = request.POST.get('category_name')
        gelen_file = request.FILES.get('file')

        if gelen_category_name:
            category.category_name = gelen_category_name
        if gelen_file:
            category.category_image = gelen_file
        category.save()
        return redirect('category')
    return render(request, "update_category.html", {
        "category": category
    })

# دالة إضافية مفيدة جداً لمسح السلة إذا علقت البيانات
def clear_cart(request):
    if 'cart' in request.session:
        del request.session['cart']
    return redirect('/')