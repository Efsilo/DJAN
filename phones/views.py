from django.shortcuts import render, get_object_or_404
from .models import Phone


def show_catalog(request):
    sort = request.GET.get('sort', 'name')
    phones = Phone.objects.all()

    if sort == 'name':
        phones = phones.order_by('name')
    elif sort == 'min_price':
        phones = phones.order_by('price')
    elif sort == 'max_price':
        phones = phones.order_by('-price')

    context = {
        'phones': phones,
        'sort': sort
    }
    return render(request, 'phones/catalog.html', context)


def show_product(request, slug):
    phone = get_object_or_404(Phone, slug=slug)
    return render(request, 'phones/phone.html', {'phone': phone})
