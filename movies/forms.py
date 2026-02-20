from django import forms

list_of_bad_words = [
    "bitch", "Epstein", "murder"
]

class CreateMovieForm(forms.Form):
    name = forms.CharField()
    genre = forms.CharField()
    image = forms.ImageField()
    rating = forms.IntegerField()

    def clean(self):
        data = self.cleaned_data
        name = data.get("name")
        if name in list_of_bad_words:
            raise forms.ValidationError("Вы нарушили правила сообщества!")
        return data
