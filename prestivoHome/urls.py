from django.urls import path

from .views import *

urlpatterns = [
    path("", home_page, name="home_page"),
    path("about-us", about_us, name="about-us"),
    path("shop", shop, name="shop"),
    path("contact-us", contact_us, name="contact-us"),
    

]
