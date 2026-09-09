from django import forms
from .models import Announcement


class AnnouncementForm(forms.ModelForm):
    class Meta:
        model = Announcement
        # exclude created_at because we'll set it in the view
        fields = ['title', 'content', 'author', 'is_important']
