from django import forms
from .models import Food


class FoodForm(forms.ModelForm):

    class Meta:
        model = Food

        fields = [
            'name',
            'category',
            'description',
            'price',
            'food_type',
            'availability',
        ]

    def clean_price(self):
        price = self.cleaned_data['price']

        if price <= 0:
            raise forms.ValidationError(
                "Price must be greater than zero."
            )

        return price