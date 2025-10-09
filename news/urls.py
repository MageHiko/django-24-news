from django.urls import path
from .views import News24List

urlpatterns = [
    path('', News24List.as_view(), name='news-list'),
]