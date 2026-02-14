from django.shortcuts import render

# Create your views here.
def financeInfo(request):
    return render(request, 'index.html')