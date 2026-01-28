from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Market, Phone, Laptop
from .serializer import MarketSerializer, PhoneSerializer, LaptopSerializer
# Create your views here.

class MarketApiWiew(APIView):

    def get(self, request, pk=None):
        print(pk)
        if pk:
            try:
                market = Market.objects.get(id=pk)
                ser = MarketSerializer(market)
            except:
                return Response(
                    {
                        'message': 'Market not found'
                    }
                )
        else:
            markets = Market.objects.all()
            ser = MarketSerializer(markets, many=True)
        return Response(ser.data)
    


    def post(self, request):
        data = MarketSerializer(data=request.data)
        if data.is_valid():
            data.save()
            return Response(data.data)
        else:
            return Response(data.errors)
        

    def put(self, request, pk=None):
        if pk:
            market = Market.objects.filter(id=pk).first()
            data = MarketSerializer(data=request.data)
            if data.is_valid():
                data.save()
                return Response(
                    {
                        'message': 'Market updated succesfully',
                        'data': data.data
                    }
                )
            else:
                return Response(data.errors)
            
        return Response(
            {
                'message': 'Market not found'
            }
        )
    

    def delete(self, request, pk=None):
        try:
            market = Market.objects.get(id=pk)
            market.delete()
            msg = 'Market deleted succesfully'
        except:
            msg = 'Market not found'
        return Response(
            {
                'message': msg
            }
        )
    


class PhoneApiWiew(APIView):

    def get(self, request, pk=None):
        print(pk)
        if pk:
            try:
                phone = Phone.objects.get(id=pk)
                ser = PhoneSerializer(phone)
            except:
                return Response(
                    {
                        'message': 'Phone not found'
                    }
                )
        else:
            phones = Phone.objects.all()
            ser = PhoneSerializer(phones, many=True)
        return Response(ser.data)
    


    def post(self, request):
        data = PhoneSerializer(data=request.data)
        if data.is_valid():
            data.save()
            return Response(data.data)
        else:
            return Response(data.errors)
        

    def put(self, request, pk=None):
        if pk:
            phone = Phone.objects.filter(id=pk).first()
            data = PhoneSerializer(data=request.data)
            if data.is_valid():
                data.save()
                return Response(
                    {
                        'message': 'Phone updated succesfully',
                        'data': data.data
                    }
                )
            else:
                return Response(data.errors)
            
        return Response(
            {
                'message': 'Phone not found'
            }
        )
    

    def delete(self, request, pk=None):
        try:
            phone = Phone.objects.get(id=pk)
            phone.delete()
            msg = 'Phone deleted succesfully'
        except:
            msg = 'Phone not found'
        return Response(
            {
                'message': msg
            }
        )
    


class LaptopApiWiew(APIView):

    def get(self, request, pk=None):
        print(pk)
        if pk:
            try:
                laptop = Laptop.objects.get(id=pk)
                ser = LaptopSerializer(laptop)
            except:
                return Response(
                    {
                        'message': 'Laptop not found'
                    }
                )
        else:
            laptops = Laptop.objects.all()
            ser = LaptopSerializer(laptops, many=True)
        return Response(ser.data)
    


    def post(self, request):
        data = LaptopSerializer(data=request.data)
        if data.is_valid():
            data.save()
            return Response(data.data)
        else:
            return Response(data.errors)
        

    def put(self, request, pk=None):
        if pk:
            laptop = Laptop.objects.filter(id=pk).first()
            data = LaptopSerializer(data=request.data)
            if data.is_valid():
                data.save()
                return Response(
                    {
                        'message': 'Laptop updated succesfully',
                        'data': data.data
                    }
                )
            else:
                return Response(data.errors)
            
        return Response(
            {
                'message': 'Laptop not found'
            }
        )
    

    def delete(self, request, pk=None):
        try:
            laptop = Laptop.objects.get(id=pk)
            laptop.delete()
            msg = 'Laptop deleted succesfully'
        except:
            msg = 'Laptop not found'
        return Response(
            {
                'message': msg
            }
        )