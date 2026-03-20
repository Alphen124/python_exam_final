from django import forms
from .models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['pro_id', 'pro_name', 'pro_type', 'pro_price', 'pro_quantity', 'pro_date']
        widgets = {
            'pro_id': forms.TextInput(attrs={'class': 'form-control'}),
            'pro_name': forms.TextInput(attrs={'class': 'form-control'}),
            'pro_type': forms.Select(attrs={'class': 'form-select'}),
            'pro_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'pro_quantity': forms.NumberInput(attrs={'class': 'form-control'}),
            'pro_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }


class SearchForm(forms.Form):
    pro_type = forms.ChoiceField(
        choices=[('', 'ทุกประเภท'), ('CPU', 'CPU'), ('RAM', 'RAM')],
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='ประเภทสินค้า',
    )
    pro_date = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        label='วันที่รับสินค้าเข้า',
    )
