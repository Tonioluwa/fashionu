from urllib.parse import quote

from django.conf import settings
from django.shortcuts import redirect
from django.views.generic import CreateView, ListView, TemplateView

from .forms import ContactForm
from .models import Contact, Gallery


class HomeView(TemplateView):
    template_name = "homepage/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["pics"] = Gallery.objects.all()[:4]
        return context


class AboutView(TemplateView):
    template_name = "homepage/about.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["about_image"] = Gallery.objects.first()
        return context


class GalleryView(ListView):
    model = Gallery
    template_name = "homepage/gallery.html"
    context_object_name = "pics"


class ContactFormView(CreateView):
    model = Contact
    form_class = ContactForm
    template_name = "homepage/contact_us.html"

    def form_valid(self, form):
        self.object = form.save()

        # Existing WhatsApp hand-off; confirm this is the business number.
        phone_number = settings.WHATSAPP_BUSINESS_NUMBER
        message = (
            "Hello! A new enquiry has been received from the website.\n\n"
            f"Name: {self.object.first_name} {self.object.last_name}\n"
            f"Email: {self.object.email}\n\n"
            f"Enquiry: {self.object.context}"
        )
        return redirect(
            f"https://wa.me/{phone_number}?text={quote(message)}"
        )
