from django.urls import path, include
from rest_framework import routers
from .views import ItemView

router = routers.DefaultRouter()
router.register('items', ItemView)

urlpatterns = [
    path('', include(router.urls))
]
