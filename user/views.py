from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

from user.forms import ProfileForm, UserForm
from .models import Profile
from notifications.utils import notify_admin
from django.contrib.auth.decorators import login_required


@login_required
def edit_profile(request):
    user = request.user
    profile = user.profile

    if request.method == 'POST':
        user_form = UserForm(request.POST, instance=user)
        profile_form = ProfileForm(request.POST, instance=profile)

      
        current_password = request.POST.get('current_password')
        new_password1 = request.POST.get('new_password1')
        new_password2 = request.POST.get('new_password2')

        if user_form.is_valid() and profile_form.is_valid():
          
            if current_password or new_password1 or new_password2:
                if not current_password:
                    messages.error(request, "Veuillez entrer votre mot de passe actuel.")
                    return redirect('edit_profile')

                if not user.check_password(current_password):
                    messages.error(request, "Mot de passe actuel incorrect.")
                    return redirect('edit_profile')

                if new_password1 != new_password2:
                    messages.error(request, "Les nouveaux mots de passe ne correspondent pas.")
                    return redirect('edit_profile')

             
                user.set_password(new_password1)

      
            user_form.save()
            profile_form.save()
            messages.success(request, "Profil mis à jour avec succès !")
            return redirect('user_dashboard') 

    else:
        user_form = UserForm(instance=user)
        profile_form = ProfileForm(instance=profile)

    return render(request, 'user/edit_profile.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })



def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        telephone = request.POST.get('telephone')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Les mots de passe ne correspondent pas.")
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Ce nom d'utilisateur existe déjà.")
            return redirect('signup')

        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name,
            email=email
        )
        Profile.objects.create(user=user, telephone=telephone)
        notify_admin(f"Nouveau compte créé : {user.username}")
        messages.success(request, "Compte créé avec succès ! Connectez-vous.")
        return redirect('login')

    return render(request, 'user/signup.html')


def login_view(request):
    if request.method == 'POST':
        identifiant = request.POST.get('username')  
        password = request.POST.get('password')

   
        if "@" in identifiant:
            try:
                user_obj = User.objects.get(email=identifiant)
                username = user_obj.username  
            except User.DoesNotExist:
                username = None
        else:
            username = identifiant  

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            
            if user.is_superuser:
                return redirect('admin_dashboard')
            else:
                return redirect('user_dashboard')
        else:
            messages.error(request, "Identifiants invalides.")
            return redirect('login')

    return render(request, 'user/login.html')
def logout_view(request):
    logout(request)
    messages.info(request, "Vous avez été déconnecté.")
    return redirect('login')

def user_list(request):
    users = User.objects.all()
    return render(request, 'user/users_list.html', {'users': users})

def add_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        password = request.POST.get('password')
        telephone = request.POST.get('telephone')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Ce nom d'utilisateur existe déjà.")
        else:
            user = User.objects.create_user(
                username=username,
                email=email,
                first_name=first_name,
                last_name=last_name,
                password=password
            )
            Profile.objects.create(user=user, telephone=telephone)
            messages.success(request, f"Utilisateur {user.username} créé avec succès.")

        return redirect('user_list')



def edit_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    profile = getattr(user, 'profile', None) 

    if request.method == 'POST':
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        password = request.POST.get('password')
        telephone = request.POST.get('telephone')

        if password:
            user.set_password(password)
        user.save()

        if profile:
            profile.telephone = telephone
            profile.save()
        else:
            Profile.objects.create(user=user, telephone=telephone)

        messages.success(request, "Utilisateur mis à jour avec succès.")
        return redirect('user_list')

    return render(request, 'users/users_list.html', {'user': user})



def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.delete()
    messages.success(request, "Utilisateur supprimé avec succès.")
    return redirect('user_list')

