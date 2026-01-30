from django.db import models

# 1. الأقسام الرئيسية (Ana Kategoriler)
class Category(models.Model):
    category_name = models.CharField(max_length=50)
    category_slug = models.SlugField(unique=True, blank=False)
    category_image = models.ImageField(upload_to="kategori_resimleri")

    class Meta:
        verbose_name = "Kategori"
        verbose_name_plural = "Kategoriler"

    def __str__(self):
        return self.category_name

# 2. المنتجات الفرعية (Ürünler / Alt Kategoriler)
# ملاحظة: تم دمج الحقول ليكون المنتج يحتوي على صورة وسعر
class SubCategory(models.Model):
    parent_category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="subcategories")
    category_name = models.CharField(max_length=100)
    category_slug = models.SlugField(max_length=120, unique=True)
    category_image = models.ImageField(upload_to='subcategory_images/', blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00) 

    class Meta:
        verbose_name = "Ürün"
        verbose_name_plural = "Ürünler"

    def __str__(self):
        return self.category_name

# 3. موديل المنتج الإضافي (اختياري - إذا كنت تستخدمه بشكل منفصل)
class Product(models.Model):
    name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Genel Ürün"
        verbose_name_plural = "Genel Ürünler"

    def __str__(self):
        return self.name