from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate


def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        password2 = request.POST.get("password2")
        first_name = request.POST.get("first_name", "")   # formda name="first_name"
        last_name = request.POST.get("last_name", "")     # formda name="last_name"
        email = request.POST.get("email")

        # Boş alan kontrolü (isteğe bağlı ama güvenlik için iyi olur)
        if not username or not password or not email:
            messages.warning(request, "Lütfen tüm zorunlu alanları doldurunuz.")
            return render(request, "register.html")

        if password != password2:
            messages.warning(request, "Şifreler eşleşmiyor!")
            return render(request, "register.html")

        if User.objects.filter(username=username).exists():
            messages.warning(request, "Bu kullanıcı adı zaten alınmış!")
            return render(request, "register.html")

        if User.objects.filter(email=email).exists():
            messages.warning(request, "Bu e-posta adresi zaten kayıtlı!")
            return render(request, "register.html")

        # Yeni kullanıcı oluştur
        new_user = User.objects.create_user(
            username=username,
            password=password,
            email=email,
            first_name=first_name,
            last_name=last_name
        )
        new_user.save()

        messages.success(request, "Kayıt başarıyla tamamlandı! Şimdi giriş yapabilirsiniz.")
        return redirect("login")  # login sayfasına yönlendir

    return render(request, "register.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Hoş geldiniz, Aladjmichi ElectroMart'a giriş yaptınız!")
            return redirect("anasayfa")  # ana sayfaya yönlendir
        else:
            messages.error(request, "Kullanıcı adı veya şifre hatalı!")
            return render(request, "login.html")

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    messages.info(request, "Başarıyla çıkış yaptınız.")
    return redirect("login")