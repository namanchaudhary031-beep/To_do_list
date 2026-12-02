from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title", "description"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "e.g. Finish assignment", "autofocus": True}),
            "description": forms.Textarea(attrs={"rows": 4, "placeholder": "Add some details (optional)"}),
        }

    def clean_title(self):
        title = self.cleaned_data["title"].strip()
        if not title:
            raise forms.ValidationError("Title cannot be blank.")
        return title
