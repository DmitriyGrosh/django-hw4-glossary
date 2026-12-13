from django.urls import path

from glossary import views

urlpatterns = [
    path("", views.home, name="home"),
    path("terms/", views.terms_list, name="terms_list"),
    path("terms/add/", views.add_term, name="add_term"),
    path("topics/add/", views.add_topic, name="add_topic"),
    path("stats/", views.stats, name="stats"),
]
