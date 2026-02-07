from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')

def about(request):
    return render(request,'about.html')


'''
code .
1.  create  the app(base) #python manage.py startapp base
2.  register it in the settings.py (myproject)
3.  create a view/function  (base app)
4.  create a urls.py file (base app)
5.  create a path for the view (base app)
6.  connect the child url with the parent url (include func) (myproject)
7.  create template in root dir
8.  register it in the settings.py (myproject)
9.  create main.html & create a block (root dir templates)
10. create a templates folder in the app(base app)
11. create a home.html(app lvl templates)
12. runserver

'''