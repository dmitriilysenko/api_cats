from django.urls import path, include

version_1_patterns = [
    path('cats/', include('cats.urls.urls_func'))
]

version_2_patterns = [
    path('cats/', include('cats.urls.urls_cbv'))
]

version_3_patterns = [
    path('cats/', include('cats.urls.urls_gen'))
]

version_4_patterns = [
    path('cats/', include('cats.urls.urls_vs'))
]

urlpatterns = [
   path('api/v1/', include(version_1_patterns)),
   path('api/v2/', include(version_2_patterns)),
   path('api/v3/', include(version_3_patterns)),
   path('api/v4/', include(version_4_patterns)),
]
