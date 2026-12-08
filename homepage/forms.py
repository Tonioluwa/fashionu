from django import forms
from .models import Contact


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ["first_name", "last_name", "email", "context"]
        labels = {
            "first_name": "First name",
            "last_name": "Last name",
            "email": "Email address",
            "context": "Tell us what you have in mind",
        }
        widgets = {
            "first_name": forms.TextInput(attrs={"autocomplete": "given-name", "placeholder": "Your first name"}),
            "last_name": forms.TextInput(attrs={"autocomplete": "family-name", "placeholder": "Your last name"}),
            "email": forms.EmailInput(attrs={"autocomplete": "email", "placeholder": "you@example.com"}),
            "context": forms.Textarea(attrs={"rows": 6, "placeholder": "Tell us about the design or enquiry..."}),
        }
