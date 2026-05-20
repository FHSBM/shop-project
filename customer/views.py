from django.shortcuts import render, redirect, get_object_or_404
from .models import Customer


def add_customer(request):

    if request.method == 'POST':

        Customer.objects.create(
            name=request.POST['name'],
            phone=request.POST['phone'],
            email=request.POST['email'],
            password=request.POST['password']
        )

    return render(request, 'customer/add_customer.html')


def show_customers(request):

    customers = Customer.objects.all()

    return render(request, 'customer/show_customers.html', {
        'customers': customers
    })


def edit_customer(request, id):

    customer = get_object_or_404(Customer, id=id)

    if request.method == 'POST':

        customer.name = request.POST['name']
        customer.phone = request.POST['phone']
        customer.email = request.POST['email']
        customer.password = request.POST['password']

        customer.save()

        return redirect('/customers/')

    return render(request, 'customer/edit_customer.html', {
        'customer': customer
    })


def delete_customer(request, id):

    customer = get_object_or_404(Customer, id=id)

    customer.delete()

    return redirect('/customers/')