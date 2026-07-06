from django import template

register = template.Library()


@register.filter
def mul(value, arg):
    """
    Multiply the value by the argument.
    Usage: {{ value|mul:3 }}
    """
    try:
        return float(value) * float(arg)
    except (ValueError, TypeError):
        return 0


@register.filter
def add_class(field, css_class):
    """
    Add CSS class to form field.
    Usage: {{ form.field|add_class:"form-control" }}
    """
    return field.as_widget(attrs={"class": css_class})


@register.filter
def currency(value):
    """
    Format value as currency.
    Usage: {{ value|currency }}
    """
    try:
        return f"\u20b9{float(value):.2f}"
    except (ValueError, TypeError):
        return "\u20b90.00"
