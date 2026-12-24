from django.http import HttpResponse

from django.test import TestCase
#fonction de test
def ci_test(request):
    return  HttpResponse("ci le test a la main ")