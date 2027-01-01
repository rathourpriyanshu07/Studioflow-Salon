from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(max_length=120, label="Your name")
    email = forms.EmailField(label="Email address")
    subject = forms.CharField(max_length=160, label="Subject")
    message = forms.CharField(widget=forms.Textarea(attrs={"rows": 5}), label="Message")
