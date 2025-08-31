from django import forms
from .models import Topic


class NewTopicForm(forms.ModelForm):
    message = forms.CharField(
        widget=forms.Textarea,
        max_length=2000,
        help_text='max length = 2000 characters'
    )

    class Meta:
        model = Topic
        fields = ['subject', 'message']

    