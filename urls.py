from django.urls import path
from.import views
app_name='pages'
urlpatterns=[
    path('',views.home,name='index'),
    path('bikes/',views.bikes_page,name='bikes'),
    path('offers/',views.offers,name='offers'),
    path('contact/',views.contact,name='contact'),
    ]