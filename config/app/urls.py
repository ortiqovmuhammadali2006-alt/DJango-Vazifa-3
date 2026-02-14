from django.urls import path


from .views import index,home,drink,fruit,vegateble,bread

urlpatterns = [
    path('',index),
    path('home/',home),
    path('drink/',drink),
    path('fruit/',fruit),
    path('vegateble/',vegateble),
    path('bread/',bread),

]

