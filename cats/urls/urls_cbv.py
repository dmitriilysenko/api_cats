from django.urls import path

from cats.views.views_cbv import APICat

urlpatterns = [
   path('', APICat.as_view()),
]
