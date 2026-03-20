from rest_framework.routers import SimpleRouter
from django.urls import include, path

from cats.views.views_vs import CatViewSet

router = SimpleRouter()
router.register('', CatViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
