
from django.urls import path
from . import views
app_name =  'app'
urlpatterns = [
    
    #path('',views.index,name='index')
    path('',views.employee_list, name="list"),
    path('create/',views.create_employee, name="create"),
    path('update/<int:pk>/',views.update_employee, name="update"),
    path('delete/<int:pk>/',views.delete_employee, name="delete")
]
