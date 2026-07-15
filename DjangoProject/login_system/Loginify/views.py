from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from .models import UserDetails
from .forms import SignupForm, LoginForm

def register_view(request):
    if 'username' in request.session:
        return redirect('success')
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account successfully created!")
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = SignupForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if 'username' in request.session:
        return redirect('success')
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('Email')
            password = form.cleaned_data.get('Password')
            try:
                user = UserDetails.objects.get(Email=email)
                if user.Password == password:
                    request.session['username'] = user.Username
                    messages.success(request, f"Welcome back, {user.Username}!")
                    return redirect('login')
                else:
                    messages.error(request, "Invalid email or password.")
            except UserDetails.DoesNotExist:
                messages.error(request, "Invalid email or password.")
        else:
            messages.error(request, "Invalid input details.")
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    request.session.flush()
    messages.info(request, "You have been successfully logged out.")
    return redirect('login')

def confirmation_view(request):
    return render(request, 'confirmation.html')

def success_view(request):
    username = request.session.get('username')
    if not username:
        messages.error(request, "Please log in to access this page.")
        return redirect('login')
    try:
        user = UserDetails.objects.get(Username=username)
    except UserDetails.DoesNotExist:
        request.session.flush()
        return redirect('login')
    return render(request, 'success.html', {'user': user})

def hello_world(request):
    return HttpResponse("Hello, world!")


from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import UserDetailsSerializer

@api_view(['GET'])
def get_all_users(request):
    users = UserDetails.objects.all()
    serializer = UserDetailsSerializer(users, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def get_user_by_email(request):
    email = request.query_params.get('email')
    name = request.query_params.get('name') or request.query_params.get('username')
    
    if not email and not name:
        return Response({"error": "Please provide an email or name query parameter."}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        if email:
            user = UserDetails.objects.get(Email=email)
        else:
            user = UserDetails.objects.get(Username=name)
        serializer = UserDetailsSerializer(user)
        return Response(serializer.data)
    except UserDetails.DoesNotExist:
        return Response({"error": "User not found."}, status=status.HTTP_404_NOT_FOUND)

@api_view(['PUT', 'PATCH', 'POST'])
def update_user(request):
    email = request.data.get('email') or request.query_params.get('email')
    username = request.data.get('username') or request.data.get('username') or request.data.get('name')
    
    if not email and not username:
        return Response({"error": "Please provide the email or username to identify the user."}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        if email:
            user = UserDetails.objects.get(Email=email)
        else:
            user = UserDetails.objects.get(Username=username)
    except UserDetails.DoesNotExist:
        return Response({"error": "User not found."}, status=status.HTTP_404_NOT_FOUND)
    
    # Check if a new primary key (Username) is being set
    new_username = request.data.get('Username') or request.data.get('new_username')
    new_email = request.data.get('Email') or request.data.get('new_email')
    new_password = request.data.get('Password') or request.data.get('new_password')
    
    if new_username and new_username != user.Username:
        if UserDetails.objects.filter(Username=new_username).exists():
            return Response({"error": "Username already exists."}, status=status.HTTP_400_BAD_REQUEST)
        
        # In Django/SQL, updating a PK requires updating the existing database record directly
        UserDetails.objects.filter(Username=user.Username).update(Username=new_username)
        # Fetch the updated instance to continue modification
        user = UserDetails.objects.get(Username=new_username)
        
    if new_email and new_email != user.Email:
        if UserDetails.objects.filter(Email=new_email).exists():
            return Response({"error": "Email already exists."}, status=status.HTTP_400_BAD_REQUEST)
        user.Email = new_email
        
    if new_password:
        if len(new_password) > 12:
            return Response({"error": "Password cannot exceed 12 characters."}, status=status.HTTP_400_BAD_REQUEST)
        user.Password = new_password
        
    user.save()
    serializer = UserDetailsSerializer(user)
    return Response(serializer.data)

@api_view(['DELETE', 'POST'])
def delete_user(request):
    email = request.query_params.get('email') or request.data.get('email')
    if not email:
        return Response({"error": "Please provide the email of the user to delete."}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        user = UserDetails.objects.get(Email=email)
        user.delete()
        return Response({"message": "User deleted successfully."}, status=status.HTTP_200_OK)
    except UserDetails.DoesNotExist:
        return Response({"error": "User not found."}, status=status.HTTP_404_NOT_FOUND)



