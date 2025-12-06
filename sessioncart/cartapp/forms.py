from django import forms

class AddItemForm(forms.Form):
    itemname = forms.CharField(label="Item Name", max_length=100)
    quantity = forms.IntegerField(label="Quantity", min_value=1)