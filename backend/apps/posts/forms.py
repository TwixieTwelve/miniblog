from django import forms
from .models import Post

class PostForm(forms.ModelForm):

    tags = forms.CharField(
        required=False,
        help_text="Введите теги через запятую (например: django, python)"
    )

    class Meta:
        model = Post
        fields = ["content", "category"]  # ❗ УБРАЛИ tags отсюда