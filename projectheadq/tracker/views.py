from django.shortcuts import render
from . models import Transaction, Category
from . forms import TransactionForm, UserRegistrationForm
from django.shortcuts import get_object_or_404,redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login 
from django.contrib.auth import logout

# Create your views here.


@login_required
def transaction_list(request):
    transactions = Transaction.objects.filter(user=request.user).order_by('-date')

    # filtering
    category_id = request.GET.get('category')
    if category_id:
        transactions = transactions.filter(category_id=category_id)

    date_filter = request.GET.get('date')
    if date_filter:
        transactions = transactions.filter(date__date=date_filter)

    categories = Category.objects.all()

    return render(request, 'transaction_list.html', {
        'transactions': transactions,
        'categories': categories,
    })

@login_required
def add_transaction(request):
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.user = request.user
            transaction.save()
            return redirect('transaction_list')
    else:
        form = TransactionForm()

    return render(request,'transaction_form.html', {'form' : form})        

@login_required
def edit_transaction(request, transaction_id):
    transaction = get_object_or_404(Transaction,pk = transaction_id, user = request.user)
    if request.method == 'POST':
        form = TransactionForm(request.POST,request.FILES, instance=transaction)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.user = request.user
            transaction.save()
            return redirect('transaction_list')
    else:
        form = TransactionForm(instance= transaction)

    return render(request,'transaction_form.html', {'form' : form})   

@login_required
def transaction_delete(request,transaction_id):
    transaction = get_object_or_404(Transaction,pk = transaction_id, user = request.user)
    if request.method == 'POST':
        transaction.delete()
        return redirect('transaction_list')
    return render(request,'transaction_delete.html', {'transaction' : transaction})   

def Register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            login (request,user)
            return redirect('transaction_list')
    else:
        form = UserRegistrationForm()
    return render(request,'registration/register.html', {'form' : form})   

@login_required
def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect("login")  # or 'transaction_list'
    return render(request, "registration/logout.html")  

