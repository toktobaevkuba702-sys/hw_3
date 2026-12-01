from django.contrib import admin
from django.contrib import admin
from .models import Buyer, Cloth, Comment, ClothTag

admin.site.register(Buyer)
admin.site.register(Cloth)
admin.site.register(Comment)
admin.site.register(ClothTag)