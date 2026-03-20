from django.urls import path

from cats.views.views_gen import CatList, CatDetail

urlpatterns = [
    path('', CatList.as_view()),
    path('<int:pk>/', CatDetail.as_view()),
]
