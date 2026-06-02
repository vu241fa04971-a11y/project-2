from django.urls import path
from .views import homepage,aboutpage,contextpage,servicespage
urlpatterns = [
    path("home/", homepage),
    path("about/", aboutpage),
    path("context/", contextpage),
    path("services/", servicespage)
]