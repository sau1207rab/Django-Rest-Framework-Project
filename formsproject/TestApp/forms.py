from django import forms
class studentForms(forms.Form):
    name = forms.CharField()
    marks = forms.IntegerField()
    rollno = forms.IntegerField()
    email = forms.EmailField()
    feedback = forms.CharField(widget=forms.Textarea)
    def clean_name(self):
        print('validate name field')
        inputname = self.cleaned_data['name']
        if len(inputname) < 4:
            raise forms.ValidationError("The minimum number of character in the name field should be 4.")
        return inputname
    def clean_rollno(self):
        print('Validating rollno field')
        inputrollno = self.cleaned_data['rollno']
        return inputrollno