from django.shortcuts import render

# Create your views here.
def result_view(request):
    return render(request,'testapp/base.html')
def movie_view(request):
    head_msg = 'Movie Information'
    sub_msg = 'KGF3 come in december'
    sub_msg2 = 'Coolie is good movie current in hall'
    type = 'Movies'
    my_dict = {'head_msg':head_msg,'sub_msg':sub_msg,'sub_msg2':sub_msg2,'type':type}
    return render(request,'testapp/movies.html',my_dict)

def sport_view(request):
    head_msg = 'Sports Information'
    sub_msg = 'IPL will start in 2026'
    sub_msg2 = 'Currently ASIA CUP going on'
    type = 'Sport'
    my_dict = {'head_msg': head_msg, 'sub_msg': sub_msg, 'sub_msg2': sub_msg2, 'type': type}
    return render(request, 'testapp/movies.html', my_dict)

def politics_view(request):
    head_msg = 'Politics Information'
    sub_msg = 'Election Will be conduct in 2029'
    sub_msg2 = 'yesterday Modi Birthday calebrated'
    type = 'Politics'
    my_dict = {'head_msg': head_msg, 'sub_msg': sub_msg, 'sub_msg2': sub_msg2, 'type': type}
    return render(request, 'testapp/movies.html', my_dict)