from django.urls import path
from . import views
urlpatterns=[
    path('',views.index,name='index'),
    path('add/',views.create_student,name='add'), #studentform.html
    path('students/',views.students,name='students'), #admindashboard.html
    path('update/<int:id>/',views.update_student,name='update'),
    path('register/',views.register_user,name='register'),
    path('login/',views.login_user,name='login'),
    path('logout/',views.logout_user,name='logout'),
    path('users/',views.user_dashboard,name='users')
]