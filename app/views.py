from django.shortcuts import render,redirect
from app.forms import *
from app.models import *
from django.contrib import messages
from django.core.mail import send_mail
from django.http import HttpResponse,HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth import authenticate,login,logout,update_session_auth_hash
from django.views.generic import ListView,DetailView,TemplateView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q

# Create your views here.
def Signup(request):
    EUO=UserMF()
    EPO=ProfileMF()
    d={'EUO':EUO,'EPO':EPO}
    if request.method=='POST':
        NMUO=UserMF(request.POST)
        NMPO=ProfileMF(request.POST,request.FILES)
        username=request.POST.get('username')
        email=request.POST.get('email')

        if User.objects.filter(username=username).exists():
            messages.info(request,'Username already present')
            return redirect('app:signup')
            
        elif User.objects.filter(email=email).exists():
            messages.info(request,'Email already present')
            return redirect('app:signup')
        
        if NMUO.is_valid() and NMPO.is_valid():
            
            MUO=NMUO.save(commit=False)
            pw=NMUO.cleaned_data['password']
            MUO.set_password(pw)
            MUO.save()

            MPO=NMPO.save(commit=False)
            MPO.username=MUO
            MPO.save()


            send_mail('Registration for flipkart',
                      'Registration successful',
                      'konathampradeep3@gmail.com',
                      [MUO.email],
                      fail_silently=False)
            return redirect('app:login_user')
        else:
            messages.info(request,'Invalid data')
            return redirect('app:signup')


    return render(request,'signup.html',d)

def login_user(request):
   if request.method=="POST":
      username=request.POST['username']
      password=request.POST['password']
      AUO=authenticate(username=username,password=password)
      if AUO:
         if AUO.is_active:
            login(request,AUO)
            request.session['username']=username
            request.session['password']=password
            return HttpResponseRedirect(reverse('app:index'))
         else:
            messages.info(request,'User is not active')
            return redirect('app:login_user')

      else:
         messages.info(request,'Invalid credentials!')
         return redirect('app:login_user')
        
   return render(request,'login_user.html')


def forgotpassword(request):
   if request.method=='POST':
      username=request.POST['un']
      password=request.POST['pw']
      UO=User.objects.filter(username=username)
      if UO:
         UO[0].set_password(password)
         UO[0].save()
         return redirect('app:login_user')
      
      else:
         messages.info(request,'username is not present')
         return render(request,'forgot_password.html')


   return render(request,'forgot_password.html')

@login_required
def logout_user(request):
   logout(request)
   return HttpResponseRedirect(reverse('app:login_user'))

@login_required
def Profile_display(request):
   username=request.session.get('username')
   UO=User.objects.get(username=username)
   PO=Profile.objects.get(username=UO)
   d={'UO':UO,'PO':PO}

   return render(request,'profile_display.html',d)


@login_required
def changepassword(request):
   if request.method=='POST':
      opw=request.POST['opw']
      npw=request.POST['npw']
      user=request.user
      if user.check_password(opw):
         user.set_password(npw)
         user.save()
         update_session_auth_hash(request,user)
         return redirect('app:index')
      else:
         messages.info(request,'old password is incorrect')
         return render(request,'changepassword.html')

   return render(request,'changepassword.html')




@login_required
def search(request):
    IO = Items.objects.all()

    if request.method == 'POST':
        search_term = request.POST.get('search_term')
        print(search_term)

        PO = Products.objects.filter(Q(name__icontains=search_term) | Q(choice__choice__icontains=search_term))
        print(PO)

        return render(request,'search.html',{'IO': IO, 'PO': PO })
    return render(request,'search.html',{'IO': IO})


   
class IndexList(LoginRequiredMixin,ListView):
       
   model=Items
   template_name='index.html'
   context_object_name='itemslist'
      


class Detail_View(LoginRequiredMixin,DetailView):
       
   model=Items
   template_name='Detail_View.html'
   context_object_name='sitem'


   def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['itemslist'] = Items.objects.all()

        return context
      



class Detail2_View(LoginRequiredMixin,DetailView):
   model=Products
   template_name='Detail2_View.html'
   context_object_name='selectproduct'


   def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['itemslist'] = Items.objects.all()
        context['cartitem']=Cart.objects.filter(user=self.request.user,name=self.object.name).exists()

        return context
   

   def post(self,request,*args, **kwargs):
      # Get the current product from url
      self.object=self.get_object()
      qty=request.POST.get('quantity')
      action=request.POST.get('action')

      if action=='cart':
         Cart.objects.get_or_create(user=request.user,name=self.object.name,
            price=self.object.price,rating=self.object.rating,image=self.object.image,quantity=qty)
         return redirect('app:Detail2_view',pk=self.object.pk)
      
      elif action=='buy':
         request.session['buy_product'] = {
        'name': self.object.name,
        'price': str(self.object.price),
        'image': self.object.image.url if self.object.image else '',
        'quantity': qty
          }
         return redirect('app:Buynow')
         
      


class cart_list(LoginRequiredMixin,ListView):
   model=Cart
   context_object_name='cartlist'
   template_name='cart.html'


   def get_queryset(self):
        return Cart.objects.filter(user=self.request.user)
   

   def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['itemslist'] = Items.objects.all()
        return context
   

   def post(self, request, *args, **kwargs):

      action = request.POST.get('action')

      if action == 'remove':
         cart_id = request.POST['cart_id']

         Cart.objects.filter(id=cart_id,user=request.user).delete()

         return redirect('app:cartlist')
      
      elif action=='buy':
         return redirect('app:Buynow')
      

@login_required
def buynow(request):
   product=request.session.get('buy_product')
   d={'product':product}

   if request.method=='POST':
      return HttpResponse('order successful')

   return render(request,'buynow.html',d)      
      



      

    














