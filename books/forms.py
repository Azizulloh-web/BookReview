from django import forms
from .models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'description', 'image','file']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Название книги'
            }),
            'author': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Автор'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Описание',
                'rows': 4
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control'
            }),
        }


def clean_title(self):
    title = self.cleaned_data['title']

    if len(title) < 2:
        raise forms.ValidationError("Слишком короткое название")

    return title

def clean_image(self):
    image = self.cleaned_data.get('image')

    if image:
        if image.size > 2 * 1024 * 1024:  # 2MB
            raise forms.ValidationError("Файл слишком большой (макс 2MB)")

    return image
