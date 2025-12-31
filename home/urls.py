# urls.py
# urls.py
from django.urls import path
from .views import *

urlpatterns = [
    path("",   Upload, name="upload"),
    path("home/", Home, name="home"),

    path("api/upload/", FileUploadView.as_view()),
    path("api/files/", FileListView.as_view()),
]
