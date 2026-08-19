from django.urls import path
from . import views


app_name = "common"


urlpatterns = [

    # Public pages
    path("", views.home, name="home"),

    path("about/",views.about,name="about" ),

    path("faq/",views.faq,name="faq"),

    path("contact/",views.contact,name="contact"),

    # Authentication
    path("login/",views.login_view,name="login"),

    path("logout/",views.logout_view, name="logout"),
]