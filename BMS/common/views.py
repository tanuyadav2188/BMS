from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect


def home(request):
    return render(request, "home.html")


def about(request):
    return render(request, "about.html")


def faq(request):
    return render(request, "faq.html")


def contact(request):
    return render(request, "contactus.html")


def login_view(request):

    # Already logged in
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            # If user was redirected to login
            # from another protected page
            next_url = request.POST.get("next")

            if next_url:
                return redirect(next_url)

            return redirect("dashboard")

        return render(
            request,
            "login.html",
            {
                "error": "Invalid username or password.",
                "username": username,
            }
        )

    return render(request, "login.html")


def logout_view(request):

    logout(request)

    return redirect("common:login")