from django.urls import path
from . import views
from django.shortcuts import redirect

urlpatterns = [
    
    path('', lambda request: redirect('login_page'), name='root_redirect'),

 
    path('login/', views.login_page, name='login_page'),
    path('login/submit/', views.perform_login, name='perform_login'),
    path('logout/', views.perform_logout, name='perform_logout'),

    
    path('register/submit/', views.register_user, name='register_user'),

    
    path('quiz/', views.quiz_page, name='quiz_page'),

    
    path('save-result/', views.save_result, name='save_result'),
]
