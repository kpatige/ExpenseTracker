from django import forms
from .models import Category, Expense
from django.core.validators import MinValueValidator


class CategoryForm(forms.ModelForm):
    """Form for creating/editing categories"""
    name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Category name (e.g., Food, Transport, Entertainment)'
        })
    )

    class Meta:
        model = Category
        fields = ['name']

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if self.user:
            # Check if category with same name already exists for this user
            if Category.objects.filter(user=self.user, name=name).exists():
                if not self.instance.pk or self.instance.name != name:
                    raise forms.ValidationError('You already have a category with this name.')
        return name


class ExpenseForm(forms.ModelForm):
    """Form for creating/editing expenses"""
    amount = forms.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)],
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': '0.00',
            'step': '0.01',
            'min': '0.01'
        })
    )
    date = forms.DateField(
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        })
    )
    description = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3,
            'placeholder': 'Optional description'
        })
    )

    class Meta:
        model = Expense
        fields = ['category', 'amount', 'date', 'description']

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        
        if self.user:
            # Filter categories to only show user's categories
            self.fields['category'].queryset = Category.objects.filter(user=self.user)
            self.fields['category'].widget.attrs.update({'class': 'form-control'})

