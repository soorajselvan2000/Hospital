from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .forms import Dr_Profile_Form
from .models import Doctor,Appoinments,User
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login, logout
from django.utils.timezone import now
from django.contrib import messages
from django.shortcuts import render, redirect
from datetime import datetime
from django.db.models import Count
from django.contrib.auth.decorators import login_required


def admin_login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(request, email=email, password=password)

        if user:
            if user.is_admin:
                login(request, user)
                
                # Redirect to the next page if available, otherwise go to appointments
                next_url = request.GET.get('next') or request.POST.get('next')
                return redirect(next_url if next_url else 'appoinments')
            else:
                return render(request, 'admin_login.html', {'error': 'Access denied. Admins only!'})
        else:
            return render(request, 'admin_login.html', {'error': 'Invalid email or password'})

    return render(request, 'admin_login.html')


@login_required(login_url='')
def admin_logout(request):
    logout(request)
    return redirect('admin-login')


@login_required(login_url='/admin-login/')
def appoinments_page(request):
    by_date = request.GET.get('by_date')
    by_doctor = request.GET.get('by_doctor')
    today = now().date()

    # Get all appointments (will be filtered based on search)
    all_appoinments = Appoinments.objects.all()

    # Apply filters ONLY to all_appointments
    if by_date:
        all_appoinments = all_appoinments.filter(date=by_date)

    if by_doctor:
        all_appoinments = all_appoinments.filter(doctor__dr_name=by_doctor)

    # Get today's appointments separately (without search filters)
    todays_appoinments = Appoinments.objects.filter(date=today)

    all_doctors = Doctor.objects.all()  # Fetch all doctors for dropdown

    context = {
        'todays_appoinments': todays_appoinments,  # Unaffected by search
        'all_appoinments': all_appoinments,  # Filtered results
        'all_doctors': all_doctors,
    }

    return render(request, 'appoinments.html', context)


@login_required(login_url='/admin-login/')
def userManagement(request):
    users = User.objects.filter(is_admin=False)
    return render(request,'userManage.html', {'users': users})


@login_required(login_url='/admin-login/')
def viewUser(request,user_id):
    users = User.objects.filter(is_admin=False)
    user = get_object_or_404(users, id=user_id)
    appoinments_taken = Appoinments.objects.filter(user=user)
    context = {'user': user, 'appoinments_taken': appoinments_taken}
    return render(request,'viewUser.html',context)


@login_required(login_url='/admin-login/')
def doctorManangement(request):
    doctors = Doctor.objects.all()
    return render(request,'doctorManage.html',{'doctors': doctors})


@login_required(login_url='/admin-login/')
def viewDoctor(request,doctor_id):
        doctors = Doctor.objects.all()
        doctor = get_object_or_404(doctors, id=doctor_id)
        return render(request,'viewDoctor.html',{'doctor': doctor})


IMAGE_FILE_TYPE = ['png', 'jpg', 'jpeg']
@login_required(login_url='/admin-login/')
def addDoctor(request):
    form = Dr_Profile_Form()

    if request.method == 'POST':
        form = Dr_Profile_Form(request.POST,request.FILES)

        if form.is_valid():
            doctor_pr = form.save(commit=False)
            file_type = doctor_pr.dr_image.name.split('.')[-1].lower()

            if file_type not in IMAGE_FILE_TYPE:
                return HttpResponse(' file type you uploaded is not supported. Please upload a PNG, JPG or JPEG file. ')
            
            doctor_pr.save()
            return redirect('doctorManage')
        
    context = {"form": form}
    return render(request,'addDoctor.html',context)


@login_required(login_url='/admin-login/')
def editDoctor(request, pk):
    doctor = Doctor.objects.get(pk=pk)
    if request.method == 'POST':
        form = Dr_Profile_Form(request.POST, request.FILES, instance=doctor)
        if form.is_valid():
            form.save()
            return redirect('doctorManage')
    else:
        form = Dr_Profile_Form(instance=doctor)
    
    return render(request, 'editDoctor.html', {'form': form})



@login_required(login_url='/admin-login/')
def disableDoctor(request,doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    if request.method == "POST":
        doctor.is_enable = not doctor.is_enable
        doctor.save()
        return redirect('viewDoctor', doctor_id=doctor.id)
    return render(request,'viewDoctor.html',{'doctor': doctor})


@login_required(login_url='/admin-login/')
def doctor_report(request):
    visits_report = []

    if request.method == 'POST':
        month = request.POST.get('month')  # Format: 'YYYY-MM'
        if month:
            year, month = map(int, month.split('-'))  # Convert to integers
            visits_report = (
                Appoinments.objects.filter(date__year=year, date__month=month)  # Correct date filtering
                .values('doctor__dr_name', 'doctor__dr_department')  # Correct reference to Doctor fields
                .annotate(total_visits=Count('id'))
                .order_by('-total_visits')
            )

    return render(request, 'report.html', {'visits_report': visits_report})


# def management(request):
#     return render(request,'index.html')






