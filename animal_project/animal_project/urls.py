"""
URL configuration for animalproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from animals.views import mammal_list,bird_list,tablegame_list,videogame_list

urlpatterns = [
    path('admin/', admin.site.urls),
    path('mammals/',mammal_list,name='mammal_list'),
    path('birds/',bird_list,name='bird_list'),
    path('tablegames/',tablegame_list,name='tablegame_list'),
    path('videogames/',videogame_list,name='videogame_list'),
]

