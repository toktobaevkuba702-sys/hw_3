from django.shortcuts import render

from django.shortcuts import render
from django.db.models import Avg
from .models import Cloth


def cloth_list(request):
    clothes = Cloth.objects.annotate(
        average_rating=Avg('comments__rating')
    )

    return render(request, 'cloth_list.html', {
        'clothes': clothes
    })
