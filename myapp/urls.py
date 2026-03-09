"""
URL configuration for life_line project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from myapp import views

urlpatterns = [

                path('login_get/',views.login_get),
                path('login_post/',views.login_post),

                path('logout_get/',views.logout_get),

                path('adminhome_get/',views.adminhome_get),

                path('changepasswword_get/',views.changepasswword_get),
                path('changepasswword_post/',views.changepasswword_post),
                path('viewreport_get/',views.viewreport_get),


                path('sentreply_get/<id>',views.sentreply_get),
                path('sentreply_post/',views.sentreply_post),


                path('approve_donor/<id>',views.approve_donor),
                path('reject_donor/<id>',views.reject_donor),

                path('view_approvedonor_get/',views.view_approvedonor_get),
                path('view_rejecteddonor_get/',views.view_rejecteddonor_get),

                path('view_donor_get/',views.view_donor_get),


                path('verify_donor_response/<id>/<rid>',views.verify_donor_response),


                path('view_feedback_get/',views.view_feedback_get),

                path('view_complaint_get/',views.view_complaint_get),

                path('view_hospital_get/',views.view_hospital_get),
                path('approve_hospital/<id>',views.approve_hospital),
                path('reject_hospital/<id>',views.reject_hospital),
                path('delete_hospital/<id>',views.delete_hospital),


                path('hospitalsignup_get/',views.hospitalsignup_get),
                path('hospitalsignup_post/',views.hospitalsignup_post),
                path('hospital_home_get/',views.hospital_home_get),
                path('Hospitalviewprofile_get/',views.Hospitalviewprofile_get),
                path('editprofile_get/<id>',views.editprofile_get),
                path('editprofile_post/',views.editprofile_post),

                path('newblood_requirement_get/',views.newblood_requirement_get),
                path('newblood_requirement_post/',views.newblood_requirement_post),
                path('viewnewblood_requirement/',views.viewnewblood_requirement),
                path('deleteblood_requirement/<id>',views.deleteblood_requirement),

                path('viewdonor_response/',views.viewdonor_response),

                path('hospital_changepasswword_get/',views.hospital_changepasswword_get),
                path('hospital_changepasswword_post/',views.hospital_changepasswword_post),


                path('sent_complaint/',views.sent_complaint),
                path('viewcomplaint_reply/',views.viewcomplaint_reply),


                path('sent_feedback/',views.sent_feedback),


                path('donor_login/',views.donor_login),
                path('donor_signup/',views.donor_signup),



                path('donor_viewprofile/',views.donor_viewprofile),
                path('donor_editprofile/',views.donor_editprofile),


                path('view_nearbyrequest/',views.view_nearbyrequest),
                path('user_acceptrequest/',views.user_acceptrequest),



                path('user_changepasswword_post/',views.user_changepasswword_post),


                path('forgetpassword_get/',views.forgetpassword_get),
                path('forgetpassword_post/',views.forgetpassword_post),
                path('android_forget_password/',views.android_forget_password),



                path('viewmy_certificate/',views.viewmy_certificate),

                path('user_previoushistory/',views.user_previoushistory),




             ]
