from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'message']
        # On stylise les champs ici pour qu'ils soient beaux en Zinc
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full bg-zinc-900 border border-zinc-800 text-white p-4 rounded-lg focus:outline-none focus:border-white transition',
                'placeholder': 'Votre nom'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'w-full bg-zinc-900 border border-zinc-800 text-white p-4 rounded-lg focus:outline-none focus:border-white transition',
                'placeholder': 'votre@email.com'
            }),
            'message': forms.Textarea(attrs={
                'class': 'w-full bg-zinc-900 border border-zinc-800 text-white p-4 rounded-lg focus:outline-none focus:border-white transition h-40',
                'placeholder': 'Parlez-moi de votre projet...'
            }),
        }