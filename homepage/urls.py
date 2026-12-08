from django.urls import path
from .views import AboutView, ContactFormView, GalleryView, HomeView

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("about/", AboutView.as_view(), name="about"),
    path("gallery/", GalleryView.as_view(), name="gallery"),
    path("contact/", ContactFormView.as_view(), name="contact"),
]
