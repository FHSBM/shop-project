from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Delivery
from rest_framework.generics import ListCreateAPIView
from .serializers import DeliverySerializer


# def register(request):

#     form = UserCreationForm()

#     if request.method == 'POST':

#         form = UserCreationForm(request.POST)

#         if form.is_valid():

#             user = form.save()

#             login(request, user)

#             return redirect('/delivery/show/')

#     return render(request, 'delivery/register.html', {
#         'form': form
#     })


# @login_required
# def add_delivery(request):

#     if request.method == 'POST':

#         Delivery.objects.create(
#             name=request.POST['name'],
#             phone=request.POST['phone'],
#             address=request.POST['address']
#         )

#     return render(request, 'delivery/add_delivery.html')


# @login_required
# def show_delivery(request):

#     deliveries = Delivery.objects.all()

#     return render(request, 'delivery/show_delivery.html', {
#         'deliveries': deliveries
#     })


# @login_required
# def edit_delivery(request, id):

#     delivery = get_object_or_404(Delivery, id=id)

#     if request.method == 'POST':

#         delivery.name = request.POST['name']
#         delivery.phone = request.POST['phone']
#         delivery.address = request.POST['address']

#         delivery.save()

#         return redirect('/delivery/show/')

#     return render(request, 'delivery/edit_delivery.html', {
#         'delivery': delivery
#     })


# def show(request):
#     return render(request, 'show.html')

# @login_required
# def delete_delivery(request, id):

#     delivery = get_object_or_404(Delivery, id=id)

#     delivery.delete()

#     return redirect('/delivery/show/')



from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Delivery


class RegisterView(View):

    def get(self, request):

        form = UserCreationForm()

        return render(request, 'delivery/register.html', {
            'form': form
        })

    def post(self, request):

        form = UserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect('/delivery/show/')

        return render(request, 'delivery/register.html', {
            'form': form
        })


class AddDeliveryView(LoginRequiredMixin, View):

    def get(self, request):

        return render(request, 'delivery/add_delivery.html')

    def post(self, request):

        Delivery.objects.create(
            name=request.POST['name'],
            phone=request.POST['phone'],
            address=request.POST['address']
        )

        return redirect('/delivery/show/')


class ShowDeliveryView(LoginRequiredMixin, View):

    def get(self, request):

        deliveries = Delivery.objects.all()

        return render(request, 'delivery/show_delivery.html', {
            'deliveries': deliveries
        })


class EditDeliveryView(LoginRequiredMixin, View):

    def get(self, request, id):

        delivery = get_object_or_404(Delivery, id=id)

        return render(request, 'delivery/edit_delivery.html', {
            'delivery': delivery
        })

    def post(self, request, id):

        delivery = get_object_or_404(Delivery, id=id)

        delivery.name = request.POST['name']
        delivery.phone = request.POST['phone']
        delivery.address = request.POST['address']

        delivery.save()

        return redirect('/delivery/show/')


class DeleteDeliveryView(LoginRequiredMixin, View):

    def get(self, request, id):

        delivery = get_object_or_404(Delivery, id=id)

        delivery.delete()

        return redirect('/delivery/show/')


class ShowView(View):

    def get(self, request):

        return render(request, 'show.html')
    
    from rest_framework.generics import ListCreateAPIView
from .serializers import DeliverySerializer


class DeliveryListCreateAPI(ListCreateAPIView):

    queryset = Delivery.objects.all()

    serializer_class = DeliverySerializer