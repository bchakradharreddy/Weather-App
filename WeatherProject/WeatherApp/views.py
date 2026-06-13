from django.shortcuts import render,redirect
import requests
from .models import Register
from django.http import HttpResponse
# Create your views here.
def index(request):
	data=None
	error=None
	if request.method=="POST":
		city=request.POST['search']
		if city:
			api='4a060f85b759c6b0e9f86ddddb437a7d'
			url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api}&units=metric"
			response=requests.get(url)
			weather=response.json()
			if 'main' in weather:

				data={
				'city':city.title(),
				'temperature':weather['main']['temp'],
				'description':weather['weather'][0]['description'],
				'humidity': weather['main']['humidity'], 
				}
		else:
			error = "city not found"
	
	return render(request,'index.html',{'data':data,'error':error})

def signup(request):
    if request.method == "POST":
        uname = request.POST.get('uname')
        email = request.POST.get('em')
        password = request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')
        if password!=confirm_password:
        	return HttpResponse("password not  match")
        Register.objects.create(name=uname, email=email, password=password)
        return redirect('/login')
 
    return render(request, 'signup.html',{})
    
def login(request):
    if request.method == "POST":
        uname = request.POST.get('uname')
        password = request.POST.get('password')
        try:
            user = Register.objects.get(name=uname, password=password)
            return redirect('/index')  # or wherever your dashboard is
        except Register.DoesNotExist:
            return HttpResponse("Invalid username or password")
    return render(request, 'login.html')

def logout(request):
	return redirect('/login')