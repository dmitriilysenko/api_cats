from django.urls import path

from cats.views.views_func import cats_list, cats_detail

urlpatterns = [
   path('', cats_list),
   path('<int:pk>/', cats_detail)
]
