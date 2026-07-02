from django.urls import path
from .views import home , add_movie, update_movie , delete_movie, register, user_login
urlpatterns=[
    path('home/',home,name='home'),
    path('addmv/',add_movie,name='add_movie'),
    path('update/<int:id>/',update_movie,name='update_movie'),
    path('delete/<int:id>/',delete_movie,name='delete_movie'),
    path('register/',register,name='register'),
    path('login/',user_login,name='user_login'),
]