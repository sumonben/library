from django.shortcuts import render

# Create your views here
from django.http import HttpResponse
from email.message import EmailMessage
from django import forms
from django.shortcuts import redirect, render
from django.contrib.auth import login,authenticate,logout
from .models import CustomUser,StudentProfile,TeacherProfile
from books.models import Department,Subject,NavItem
from django.core.validators import validate_email
from django.contrib.sites.shortcuts import get_current_site
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.template.loader import render_to_string
from django.contrib.auth.tokens import default_token_generator

# Create your views here.def loginView(request):
def Register(request):

    if request.method == 'GET':
            user = CustomUser.objects.all
            departmant=Department.objects.all()
            navitems=NavItem.objects.all()
            subjects=Subject.objects.all()
            #serializer = UserRegisterSerializer(user,many=True)
            return render(request,'accounts/register.html',{ 'user': user,'department': departmant,'navitems':navitems})
        
    if request.method == 'POST':
        print(request.POST)
        user_type=request.POST['user_type']
        email_get=request.POST['email']

        try:
            validate_email( request.POST['email'] )
            email1= True
        except forms.ValidationError:
            email1= False
        phone1=request.POST['phone']
        password1=request.POST['password']
        password_confirmation1=request.POST['password_confirmation']

        if email1 is False:
            email='Please enter valid Email'
        else:
            email=None
        if len(phone1)>11 and len(phone1)<11:
            phone='Please enter valid Phone Number'
        else:
            phone=None

            
        if password1!=password_confirmation1:
            password='Password not matched'
        else:
            password=None
        
        if CustomUser.objects.filter(email=email_get).exists():
            email='Email Already Exist'
        if CustomUser.objects.filter(phone=phone1).exists():
            phone='Phone Number Already Exist'
        
        if email is None and password is None and phone is None:
            
            print("sumon hello")
            user=CustomUser.objects.create_user(
              request.POST['email'],
              name=request.POST['name'],
              phone=request.POST['phone'],
              user_type=request.POST['user_type'],
              password=request.POST['password'],
              email_is_verified=False
            )
            departmant1=Department.objects.get(id=request.POST['department'])

            if user_type =='student':
                print("Student Profile")
                student=StudentProfile.objects.create(name=request.POST['name'],roll=request.POST['roll'],library_card_no=request.POST['library_card_no'],session=request.POST['session'],department=departmant1,user=user,image=None)
            if user_type == 'teacher':
                student=TeacherProfile.objects.create(name=request.POST['name'],service_id=request.POST['service_id'],designation=request.POST['designation'],department=departmant1,user=user)
            '''current_site = get_current_site(request)
            email = user.email
            subject = "Verify Email"
            message = render_to_string('registration/verify_email_message.html', {
                'request': request,
                'user': user,
                'domain': current_site.domain,
                'uid':urlsafe_base64_encode(force_bytes(user.pk)),
                'token':default_token_generator.make_token(user),
            })
            email = EmailMessage(
                subject, message, to=[email]
            )
            email.content_subtype = 'html'
            email.send()'''
            departmant=Department.objects.all()

            return render(request, "accounts/register.html", {"user":user,'department':departmant,"success": "Account Created Succesfully, A verifcation Email sent to your email address(Find in spam if not found in inbox).verify email to active your account "})
               
        else:
            print("sumon wrong")
            departmant=Department.objects.all()
            return render(request, "accounts/register.html", {'email': email,'department':departmant,'phone':phone,'password':password})


def Login(request):
      
    if request.method == 'GET':
        context = ''
        if request.user.is_authenticated:
            return redirect('dashboard')
        navitems=NavItem.objects.all()
        subjects=Subject.objects.all()  
        return render(request, 'accounts/login.html', {'context': context,'navitems':navitems})
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']
        
        if CustomUser.objects.filter(email=email).exists() is False:
            email='Email not exist in user system!! '
            return render(request, 'accounts/login.html', {'email': email})

        user = authenticate(request, username=email, password=password)
        if user is not None:
            error=login(request, user)
            print(error)
            return redirect('dashboard')
            # Redirect to a success page.
            ...
        else:
            
            password='Your Creadentials do not match, Please try again!!'
            return render(request, 'accounts/login.html', {'password': password})
            # Return an 'invalid login' error message
def Dashboard(request):
    return HttpResponse("You are logged in")