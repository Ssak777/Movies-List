from django.shortcuts import render, redirect, get_object_or_404

# Create your views here.
from .models import Movies
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login


def home(request):
    movies=Movies.objects.all()
    return render(request,'home.html', {'movies':movies})

def add_movie(request):
    if request.method=="POST":
        moviename=request.POST.get('moviename')
        genre=request.POST.get('genre')
        rating=request.POST.get('rating')
        watched=request.POST.get('watched')
        description=request.POST.get('description')
        photo=request.FILES.get('photo')
        if not moviename or not genre or not rating or not watched or not description or not photo:
            messages.error(request,"ALL the data are not entered .")
            return redirect('add_movie')
        Movies.objects.create(
            moviename=moviename,
            genre=genre,
            rating=float(rating),
            watched=watched,
            description=description,
            photo=photo
            )
        messages.success(request,"All the data have been entered")
        return redirect('home')
    return render(request,'add_movie.html')
def update_movie(request,id):
    movie= get_object_or_404(Movies,id=id)
    if request.method=="POST":
        movie.moviename=request.POST.get('moviename')
        movie.genre=request.POST.get('genre')
        movie.rating=request.POST.get('rating')
        movie.watched=request.POST.get('watched')
        movie.description=request.POST.get('description')
        movie.photo=request.FILES.get('photo')
        movie.save()

        messages.success(request,"The Movie Data has been updated")
        return redirect('home')
    return render(request,'update_movie.html',{'movie':movie})

def delete_movie(request,id):
    movie=get_object_or_404(Movies,id=id)
    if request.method=="POST":
        movie.delete()

        messages.success(request,"The selected movie data has been deleted")
        return redirect(home)
    return render(request,'delete_movie.html',{'movie':movie})
def register(request):
    if request.method=="POST":
        username= request.POST.get('username')
        password=request.POST.get('password')
        

        if not username or not password:
            messages.error(request,"All the requested data have not been filled")
            return redirect('register')
        
        if User.objects.filter(username=username).exists():
            messages.error(request,"This username already exsists")
            return redirect('register')
        
       
        
        User.objects.create_user(username=username,password=password)
        messages.success(request,"The following data has been created")
        return redirect('user_login')
    
    return render(request,'register.html') 
def user_login(request):
    if request.method =="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')

        user=authenticate(request, username=username, password=password)
        if user is not None:
            login(request,user)
            messages.success(request,"All the requested data have been entered")
            return redirect('home')
        else:
            messages.error(request,"Invalid data has been entered")
            return redirect('user_login')
        
    return render(request,'user_login.html')

