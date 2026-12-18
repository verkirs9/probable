from django.shortcuts import render

from animals.models import MAMMALS,BIRDS,TABLEGAMES,VIDEOGAMES

# Create your views here.
def mammal_list(request):
    query=request.GET.get('search','')
    if query:
        filtered=[]
        for m in MAMMALS:
            if query.lower() in m.get_name().lower() or query.lower() in m.get_habitat().lower():
                filtered.append(m)
    else:
        filtered=MAMMALS
    return render(request,"animals/mammal_list.html",
                  {"mammals":filtered,
                  'search_query':query})
def bird_list(request):
    query=request.GET.get('search','')
    if query:
        filtered=[]
        for m in BIRDS:
            if query.isnumeric():
                if int(query)==m.get_wing_span():
                    filtered.append(m)
            else:
                if query.lower() in m.get_name().lower():
                    filtered.append(m)
    else:
        filtered=BIRDS
    return render(request,"animals/bird_list.html",
                  {"birds":filtered,
                  'search_query':query})
def tablegame_list(request):
    query=request.GET.get('search','')
    if query:
        filtered=[]
        for m in TABLEGAMES:
            if query.lower() in m.get_name().lower() or query.lower() in m.get_playercount().lower():
                filtered.append(m)
    else:
        filtered=TABLEGAMES
    return render(request,"animals/tablegame_list.html",
                  {"tablegames":filtered,
                  'search_query':query})
def videogame_list(request):
    query=request.GET.get('search','')
    if query:
        filtered=[]
        for m in VIDEOGAMES:
            if query.lower() in m.get_name().lower() or query.lower() in m.get_platform().lower():
                filtered.append(m)
    else:
        filtered=VIDEOGAMES
    return render(request,"animals/videogame_list.html",
                  {"videogames":filtered,
                  'search_query':query})


