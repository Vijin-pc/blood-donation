import smtplib
from datetime import datetime, date
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from django.contrib import messages
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import Group
from django.core.files.storage import FileSystemStorage
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.contrib.auth.models import User


# Create your views here.
from myapp.models import Hospital, Donor, Complaint, Feedback, Request, Donor_request


def login_get(request):
    return render(request,'login.html')

def login_post(request):
    username=request.POST['username']
    password=request.POST['password']
    check=authenticate(request,username=username,password=password)
    if check is not None:
        login(request,check)
        if check.groups.filter(name='Admin').exists():
            messages.success(request,'Admin Login Succesfull')
            return redirect('/myapp/adminhome_get/')

        elif check.groups.filter(name='Hospital').exists() and Hospital.objects.filter(status='Approved',USER=check).exists():
            messages.success(request,'Hospital Login Succesfull')
            return redirect('/myapp/hospital_home_get/')

        else:
            messages.error(request,'Login Failed')
            return redirect('/myapp/login_get/')
    else:
        messages.error(request, 'Login Failed')
        return redirect('/myapp/login_get/')


@login_required(login_url='/myapp/login_get/')
def logout_get(request):
    logout(request)
    messages.success(request,'Logout Successfully')
    return redirect('/myapp/login_get/')



@login_required(login_url='/myapp/login_get/')
def adminhome_get(request):
    return render(request,'admin/adminhome.html')


@login_required(login_url='/myapp/login_get/')
def view_hospital_get(request):
    a=Hospital.objects.all()
    return render(request,'admin/viewhospital.html',{'data':a})

@login_required(login_url='/myapp/login_get/')
def approve_hospital(request,id):
    Hospital.objects.filter(id=id).update(status='Approved')
    messages.success(request,'Hospital Approved Succesfully')
    return redirect('/myapp/view_hospital_get/')

@login_required(login_url='/myapp/login_get/')
def reject_hospital(request,id):
    Hospital.objects.filter(id=id).update(status='Rejected')
    messages.success(request,'Hospital Rejected Succesfully')
    return redirect('/myapp/view_hospital_get/')


@login_required(login_url='/myapp/login_get/')
def view_donor_get(request):
    a=Donor.objects.all()
    return render(request,'admin/view donor.html',{'data':a})

@login_required(login_url='/myapp/login_get/')
def view_approvedonor_get(request):
    a=Donor.objects.filter(status="approved")
    return render(request,'admin/view approved donors.html',{'data':a})

@login_required(login_url='/myapp/login_get/')
def view_rejecteddonor_get(request):
    a=Donor.objects.filter(status="rejected")
    return render(request,'admin/view rejected donors.html',{'data':a})

@login_required(login_url='/myapp/login_get/')
def approve_donor(request,id):
    Donor.objects.filter(id=id).update(status='approved')
    return redirect('/myapp/view_donor_get/#a')

@login_required(login_url='/myapp/login_get/')
def reject_donor(request,id):
    Donor.objects.filter(id=id).update(status='rejected')
    return redirect('/myapp/view_donor_get/#a')


@login_required(login_url='/myapp/login_get/')
def view_complaint_get(request):
    a=Complaint.objects.all().order_by('-id')
    return render(request,'admin/viewcomplaint.html',{'data':a})


@login_required(login_url='/myapp/login_get/')
def sentreply_get(request,id):
    return render(request,'admin/sent_reply.html',{'id':id})

def sentreply_post(request):
    id=request.POST['id']
    reply=request.POST['reply']

    a=Complaint.objects.get(id=id)
    a.reply=reply
    a.date=datetime.now().date()
    a.status='Replied'
    a.save()
    messages.success(request,'Replied Succesfully')
    return redirect('/myapp/view_complaint_get/#a')


@login_required(login_url='/myapp/login_get/')
def changepasswword_get(request):
    return render(request,'admin/changepassword.html')

def changepasswword_post(request):
    currentpass=request.POST['currentpass']
    newpass=request.POST['newpass']
    confirmnewpass=request.POST['confirmnewpass']
    data=request.user
    if data.check_password(currentpass):
        if newpass==confirmnewpass:
            data.set_password(newpass)
            data.save()
            messages.success(request,'Password Changed Succesfully')
            return redirect('/myapp/login_get/')
        else:
            messages.error(request,'New and Confirm Password Do not Match')
            return redirect('/myapp/changepasswword_get/')
    else:
        messages.error(request,'Current Password Do Not Match')
        return redirect('/myapp/changepasswword_get/')



@login_required(login_url='/myapp/login_get/')
def viewreport_get(request):
    a=Request.objects.all()
    return render(request,'admin/report.html',{'data':a})



@login_required(login_url='/myapp/login_get/')
def view_feedback_get(request):
    a=Feedback.objects.all().order_by('-id')
    return render(request,'admin/View feedback.html',{'data':a})


# @login_required(login_url='/myapp/login_get/')
def hospitalsignup_get(request):
    return render(request,'hospital/signup.html')

def hospitalsignup_post(request):
    name=request.POST['name']
    latitude=request.POST['latitude']
    longitude=request.POST['longitude']
    photo=request.FILES['photo']
    email=request.POST['email']
    mobile_no=request.POST['mobile_no']
    place=request.POST['place']
    city=request.POST['city']
    pincode=request.POST['pincode']
    password=request.POST['password']

    b=User.objects.create_user(username=email,password=password)
    b.groups.add(Group.objects.get(name='Hospital'))


    fs=FileSystemStorage()
    date=datetime.now().strftime('%Y%m%d%H%M%S')
    fs.save(date,photo)
    path=fs.url(date)

    a=Hospital()
    a.name=name
    a.latitude=latitude
    a.longitude=longitude
    a.photo=path
    a.email=email
    a.contact_no=mobile_no
    a.place=place
    a.city=city
    a.pincode=pincode
    a.status='pending'
    a.USER=b
    a.save()
    messages.success(request,'Signup Successfully')
    return redirect('/myapp/login_get/')



@login_required(login_url='/myapp/login_get/')
def hospital_home_get(request):
    return render(request,'hospital/Hospital_home.html')


@login_required(login_url='/myapp/login_get/')
def Hospitalviewprofile_get(request):
    a=Hospital.objects.get(USER=request.user)
    return render(request,'hospital/hospitalviewprofile.html',{'data':a})



@login_required(login_url='/myapp/login_get/')
def editprofile_get(request,id):
    a=Hospital.objects.get(id=id)
    return render(request,'hospital/editprofile.html',{'data':a})

def editprofile_post(request):
    id=request.POST['id']
    name=request.POST['name']
    latitude=request.POST['latitude']
    longitude=request.POST['longitude']
    email=request.POST['email']
    mobile_no=request.POST['mobile_no']
    place=request.POST['place']
    city=request.POST['city']
    pincode=request.POST['pincode']

    a=Hospital.objects.get(id=id)

    if 'photo' in request.FILES:
        photo = request.FILES['photo']
        fs = FileSystemStorage()
        date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
        fs.save(date, photo)
        path = fs.url(date)
        a.photo = path
        a.save()

    a.name=name
    a.latitude=latitude
    a.longitude=longitude
    a.email=email
    a.contact_no=mobile_no
    a.place=place
    a.city=city
    a.pincode=pincode
    a.save()
    messages.success(request,'Profile Updated Succesfully' )
    return redirect('/myapp/Hospitalviewprofile_get/')




@login_required(login_url='/myapp/login_get/')
def newblood_requirement_get(request):
    return render(request,'hospital/bloodrequirement.html')

def newblood_requirement_post(request):
    unit=request.POST['unit']
    blood_group=request.POST['blood_group']
    patient_name=request.POST['patient_name']
    disease=request.POST['disease']
    bystander_name=request.POST['bystander_name']
    place=request.POST['place']
    pincode=request.POST['pincode']
    a=Request()
    a.unit=unit
    a.blood_group=blood_group
    a.patient_name=patient_name
    a.disease=disease
    a.bystander_name=bystander_name
    a.place=place
    a.pincode=pincode
    a.date=datetime.now().date()
    a.status='pending'
    a.HOSPITAL=Hospital.objects.get(USER=request.user)
    a.save()
    messages.success(request,'New Requirement Posted Succesfully')
    return redirect('/myapp/viewnewblood_requirement/#a')



@login_required(login_url='/myapp/login_get/')
def viewnewblood_requirement(request):
    a=Request.objects.all().order_by('-id')
    return render(request,'hospital/viewblood_requirement.html',{'data':a})

@login_required(login_url='/myapp/login_get/')
def deleteblood_requirement(request,id):
    Request.objects.get(id=id).delete()
    messages.success(request,'Requirement Deletetd Succesfully')
    return redirect('/myapp/viewnewblood_requirement/#a')


@login_required(login_url='/myapp/login_get/')
def viewdonor_response(request):
    a=Donor_request.objects.all()
    return render(request,'hospital/viewdonor_response.html',{'data':a})


@login_required(login_url='/myapp/login_get/')
def verify_donor_response(request, id, rid):
    a = Donor_request.objects.get(id=id)
    a.status = 'verified'
    a.save()

    b = Request.objects.get(id=rid)
    b.unit = int(b.unit) - 1
    b.save()

    return redirect('/myapp/viewdonor_response/')


@login_required(login_url='/myapp/login_get/')
def hospital_changepasswword_get(request):
    return render(request,'hospital/hospital_changepassword.html')

def hospital_changepasswword_post(request):
    currentpass=request.POST['currentpass']
    newpass=request.POST['newpass']
    confirmnewpass=request.POST['confirmnewpass']
    data=request.user
    if data.check_password(currentpass):
        if newpass==confirmnewpass:
            data.set_password(newpass)
            data.save()
            messages.success(request,'Password Changed Succesfully')
            return redirect('/myapp/login_get/')
        else:
            messages.error(request,'New and Confirm Password Do not Match')
            return redirect('/myapp/hospital_changepasswword_get/')
    else:
        messages.error(request,'Current Password Do Not Match')
        return redirect('/myapp/hospital_changepasswword_get/')


#
# def donor_login(request):
#     username=request.POST['username']
#     password=request.POST['password']
#     check=authenticate(request,username=username,password=password)
#     if check is not None:
#         login(request,check)
#         if check.groups.filter(name='Donor').exists()and Donor.objects.filter(status='Approved',USER=check).exists():
#             return JsonResponse({'status':'ok','lid':str(check.id)})
#         else:
#             return JsonResponse({'status':'no'})
#     else:
#         return JsonResponse({'status':'no'})



from django.contrib.auth import authenticate, login
from .models import Donor_request, Donor

def donor_login(request):

    username = request.POST['username']
    password = request.POST['password']

    check = authenticate(request, username=username, password=password)
    print(check,"iii")

    if check is not None:

        login(request, check)
        print("aaaaa")

        donations = Donor_request.objects.filter(status='verified')

        donor_list = []

        for i in donations:

            next_donation_date = i.date.date() + timedelta(days=90)

            pending_days = (next_donation_date - datetime.now().date()).days

            print(pending_days,"iiiiiiiiiiiiiiii")

            if pending_days <= 0:
                donor_list.append({
                    'phone': i.DONOR.mobile_no
                })

        print(donor_list)

        if check.groups.filter(name='Donor').exists() and Donor.objects.filter(status='Approved', USER=check).exists():

            return JsonResponse({
                'status': 'ok',
                'lid': str(check.id),
                'recent_donors': donor_list
            })

        else:
            return JsonResponse({'status': 'no'})

    else:
        return JsonResponse({'status': 'no'})

def donor_signup(request):
    name=request.POST['name']
    photo=request.FILES['photo']
    dob=request.POST['dob']
    email=request.POST['email']
    gender=request.POST['gender']
    mobile_no=request.POST['mobile_no']
    blood_group=request.POST['blood_group']
    place=request.POST['place']
    city=request.POST['city']
    pincode=request.POST['pincode']
    password=request.POST['password']
    confirmpassword=request.POST['confirmpassword']

    if User.objects.filter(username=email):
        return JsonResponse({'status':'no','message':'email already exist'})

    if password!=confirmpassword:
        return JsonResponse({'status':'Password does not match'})

    b=User.objects.create_user(username=email,password=password)
    b.groups.add(Group.objects.get(name='Donor'))
    b.save()

    fs=FileSystemStorage()
    date=datetime.now().strftime('%Y%m%d%H%M%S')+'.jpg'
    fs.save(date,photo)
    path=fs.url(date)

    a=Donor()
    a.name=name
    a.photo=path
    a.dob=dob
    a.email=email
    a.gender=gender
    a.mobile_no=mobile_no
    a.blood_group=blood_group
    a.place=place
    a.city=city
    a.pincode=pincode
    a.status='pending'
    a.USER=b
    a.save()
    return JsonResponse({'status':'ok'})



def donor_viewprofile(request):
    lid=request.POST['lid']
    a=Donor.objects.get(USER=lid)
    return JsonResponse({'status':'ok',
                         'name':a.name,
                         'photo':a.photo,
                         'gender':a.gender,
                         'dob':a.dob,
                         'email':a.email,
                         'mobile_no':a.mobile_no,
                         'blood_group':a.blood_group,
                         'place':a.place,
                         'city':a.city,
                         'pincode':a.pincode,
                         })


def donor_editprofile(request):
    lid=request.POST['lid']
    name=request.POST['name']
    photo=request.FILES['photo']
    dob=request.POST['dob']
    email=request.POST['email']
    gender=request.POST['gender']
    mobile_no=request.POST['mobile_no']
    blood_group=request.POST['blood_group']
    place=request.POST['place']
    city=request.POST['city']
    pincode=request.POST['pincode']

    fs=FileSystemStorage()
    date=datetime.now().strftime('%Y%m%d%H%M%S')+'.jpg'
    fs.save(date,photo)
    path=fs.url(date)

    b=User.objects.get(id=lid)
    b.username=email
    b.save()

    a=Donor.objects.get(USER=lid)
    a.name=name
    a.photo=path
    a.dob=dob
    a.email=email
    a.gender=gender
    a.mobile_no=mobile_no
    a.blood_group=blood_group
    a.place=place
    a.city=city
    a.pincode=pincode
    a.save()
    return JsonResponse({'status':'ok'})






from django.http import JsonResponse
from datetime import datetime, timedelta
from .models import Request, Donor_request

def view_nearbyrequest(request):
    from datetime import datetime

    lid = request.POST['lid']
    a = Request.objects.all()

    three_months_ago = datetime.now().date() - timedelta(days=90)

    last_donation = Donor_request.objects.filter(
        DONOR__USER_id=lid,
        status='verified',
        date__gte=three_months_ago
    ).order_by('-date').first()

    if last_donation:
        next_donation_date = last_donation.date.date() + timedelta(days=90)
        pending_days = (next_donation_date - datetime.now().date()).days

        return JsonResponse({
            'status': 'no',
            'message': f'Already donated. You can donate after {pending_days} days'
        })

    l = []
    for i in a:
        l.append({
            'id': i.id,
            'unit': i.unit,
            'blood_group': i.blood_group,
            'patient_name': i.patient_name,
            'disease': i.disease,
            'bystander_name': i.bystander_name,
            'place': i.place,
            'pincode': i.pincode,
            'date': i.date,
            'statuss': i.status,
            'hospital': i.HOSPITAL.name,
            'latitude': i.HOSPITAL.latitude,
            'longitude': i.HOSPITAL.longitude,
        })

    print(l)

    return JsonResponse({'status': 'ok', 'data': l})

def user_acceptrequest(request):
    id=request.POST['id']
    req=Request.objects.get(id=id)
    lid=request.POST['lid']
    user=Donor.objects.get(USER_id=lid)
    b=Donor_request.objects.all()
    print(user,b)
    for i in b:
        print(i)
        if i.DONOR == user and i.REQUEST == req:
            print('hello')
            return JsonResponse({'status':'no'})
    print('hi')
    a = Donor_request()
    a.date = datetime.now().today()
    a.status = 'accepted'
    a.DONOR = Donor.objects.get(USER_id=lid)
    a.REQUEST = Request.objects.get(id=id)
    a.save()
    return JsonResponse({'status': 'ok'})




def sent_complaint(request):
    lid=request.POST['lid']
    complaint=request.POST['complaint']
    obj=Complaint()
    obj.complaint=complaint
    obj.reply='pending'
    obj.status='pending'
    obj.date=datetime.now().date()
    obj.DONOR=Donor.objects.get(USER=lid)
    obj.save()
    return JsonResponse({'status':'ok'})

def viewcomplaint_reply(request):
    lid=request.POST['lid']
    obj=Complaint.objects.filter(DONOR__USER_id=lid)
    l=[]
    for i in obj:
        l.append({'id':i.id,
                  'date':i.date,
                  'status':i.status,
                  'complaint':i.complaint,
                  'reply':i.reply,
                  })
    print(l)
    return JsonResponse({'status':'ok','data':l})


def delete_hospital(request,id):
    Hospital.objects.get(id=id).delete()
    return redirect('/myapp/view_hospital_get/#a')



def sent_feedback(request):
    lid=request.POST['lid']
    rating=request.POST['rating']
    review=request.POST['review']
    obj=Feedback()
    obj.date=datetime.now().date()
    obj.rating=rating
    obj.review=review
    obj.DONOR=Donor.objects.get(USER=lid)
    obj.save()
    return JsonResponse({'status':'ok'})




def user_changepasswword_post(request):
    id=request.POST['lid']
    currentpass=request.POST['currentpass']
    newpass=request.POST['newpass']
    confirmnewpass=request.POST['confirmnewpass']
    data=User.objects.get(id=id)
    if data.check_password(currentpass):
        if newpass==confirmnewpass:
            data.set_password(newpass)
            data.save()
            return JsonResponse({'status': 'ok'})
        else:
            return JsonResponse({'status': 'no'})
    else:
        return JsonResponse({'status': 'no'})


def forgetpassword_get(req):
    return render(req,'forgot_password.html')

def forgetpassword_post(req):
    if req.method == 'POST':
        email = req.POST.get('forget','').strip()
        try:
            user=User.objects.get(username=email)
        except User.DoesNotExist:
            messages.warning(req,'Email does not exist')
            return redirect('/myapp/login_get/')
        import random
        psw = random.randint(1000,9999)

        user.set_password(str(psw))
        user.save()

        try:
            server=smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login('dilseinfo123@gmail.com', 'yshxqupyegmeadas')

            subject = "Password Reset - Construction App"
            body = "Your new password is: "+str(psw)
            msg = f"Subject: {subject}\n\n{body}"

            server.sendmail("dilseinfo123@gmail.com",email, msg)
            server.quit()

            messages.success(req,'Password Send Successfuly')
            return  redirect('/myapp/login_get/')
        except Exception as e:
            messages.warning(req,'Faild to Send')
            return  redirect('/myapp/login_get/')


    messages.warning(req,'Faild to Send')
    return redirect('/myapp/login_get/')


def android_forget_password(req):
    email = req.POST['username']
    if not email:
        return JsonResponse({'status': 'error'})

    try:
        user = User.objects.get(username=email)
        print(email)

        # generate new password
        import random
        new_pass = str(random.randint(1000, 9999))
        user.password = make_password(new_pass)
        user.save()

        # Email configuration
        smtp_server = "smtp.gmail.com"
        smtp_port = 587
        sender_email = "rentify81@gmail.com"
        app_password = "astifnamcqccfsff"  # Replace with your actual app password

        # Create email message
        subject = "Your New Password"
        body = f"Your new password is:{new_pass}"
        message = MIMEMultipart()
        message['From'] = sender_email
        message['To'] = email
        message['Subject'] = subject
        message.attach(MIMEText(body, "plain"))

        # send email
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(sender_email, app_password)
        server.send_message(message)
        server.quit()
        return JsonResponse({'status': 'ok'})
    except User.DoesNotExist:
        return JsonResponse({'status': 'error'})
    except Exception as e:
        return JsonResponse({'status': 'error'})


def viewmy_certificate(request):
    lid=request.POST['lid']
    data=Donor_request.objects.get(DONOR__USER_id=lid)
    return JsonResponse({
        'status':'ok',
        'date':data.date,
        'DONOR_name':data.DONOR.name,
        'DONOR_email':data.DONOR.email,
        'DONOR_mobile_no':data.DONOR.mobile_no,
        'donation_status':data.status,
        'unit':data.REQUEST.unit,
        'blood_group':data.REQUEST.blood_group,
        'patient_name':data.REQUEST.patient_name,
        'disease':data.REQUEST.disease,
        'bystander_name':data.REQUEST.bystander_name,
        'place':data.REQUEST.place,
        'pincode':data.REQUEST.pincode,
    })

#
#
# user=User.objects.get(username = 'vijinpc27@gmail.com')
# user.set_password('123456')
# user.save()
#


def user_previoushistory(request):
    lid=request.POST['lid']
    l=[]
    data=Donor_request.objects.filter(DONOR__USER_id=lid)
    for i in data:
        l.append({
            'id':i.id,
            'date':i.date,
            'status':i.status,
            'unit':1,
            'blood_group':i.REQUEST.patient_name,
            'patient_name':i.REQUEST.patient_name,
            'disease':i.REQUEST.disease,
            'bystander_name':i.REQUEST.bystander_name,
            'place':i.REQUEST.place,
            'pincode':i.REQUEST.pincode,
        })

    return JsonResponse({'status': 'ok','data':l})






