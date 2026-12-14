from django.contrib import admin
from django.http import HttpRequest, HttpResponse
from django.urls import path


def page(request: HttpRequest) -> HttpResponse:
    return HttpResponse('ok')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('private/', page),
    path('public/', page),
]
