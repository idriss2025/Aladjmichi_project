from django.contrib import admin
from .models import Category, SubCategory

# 1. إعداد المنتجات لتظهر داخل القسم الرئيسي
class SubCategoryInline(admin.TabularInline):
    model = SubCategory
    extra = 1
    # تأكدنا من وضع price هنا
    fields = ["category_name", "category_slug", "price", "category_image"]
    prepopulated_fields = {'category_slug': ('category_name',)}

# 2. لوحة تحكم الأقسام الرئيسية
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("category_name", "category_slug", "id") 
    search_fields = ["category_name", "category_slug"]
    prepopulated_fields = {'category_slug': ('category_name',)}
    inlines = [SubCategoryInline]

# 3. لوحة تحكم المنتجات (الأقسام الفرعية)
@admin.register(SubCategory)
class SubCategoryAdmin(admin.ModelAdmin):
    # السعر (price) موجود هنا للعرض والتعديل المباشر
    list_display = ["category_name", "parent_category", "price", "category_slug"]
    list_editable = ["price"] 
    list_filter = ["parent_category"]
    search_fields = ["category_name"]
    prepopulated_fields = {'category_slug': ('category_name',)}