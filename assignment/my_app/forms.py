from django import forms

class UploadFileForm(forms.Form):
    document = forms.FileField()

class PeselForm(forms.Form):
    pesel = forms.CharField(
        min_length=11, max_length=11)
    def clean_pesel(self):
        v = self.cleaned_data['pesel']
        if not v.isdigit():
            raise forms.ValidationError('Only numbers')
        return v
