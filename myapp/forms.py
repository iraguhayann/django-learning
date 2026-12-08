from django import forms
from django.contrib.auth import get_user_model
from .models import Profile, Post, Tag

User = get_user_model()


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["bio", "location", "birth_date"]
        widgets = {
            "birth_date": forms.DateInput(attrs={"type": "date"}),
        }


class PostForm(forms.ModelForm):
    tagged_users = forms.ModelMultipleChoiceField(
        queryset=User.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
    )

    class Meta:
        model = Post
        # "author" is left out: the view sets it from the URL
        fields = ["title", "content", "tags", "tagged_users"]
        widgets = {
            # one tick box per tag (instead of a list)
            "tags": forms.CheckboxSelectMultiple,
        }


class TagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = ["name"]
