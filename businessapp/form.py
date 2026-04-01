from django import forms
from businessapp.models import SendMessage


class MessageForm(forms.ModelForm):
    class Meta:
        model=SendMessage
        fields='__all__'