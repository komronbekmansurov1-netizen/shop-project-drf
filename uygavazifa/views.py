from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Maktab, Oquvchi, Oqituvchi, Gurux
from .serializer import MaktabSerializer, OqituvchiSerializer, OquvchiSerializer, GuruxSerializer
from rest_framework.permissions import IsAuthenticated, AllowAny
# Create your views here.

class MaktabApiVIew(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request, pk=None):
        print(pk)
        if pk:
            try:
                maktab = Maktab.objects.get(id=pk)
                ser = MaktabSerializer(maktab)
            except:
                return Response({
                    "message": "Maktab not found"
                })
        else:
            maktablar = Maktab.objects.all()
            ser = MaktabSerializer(maktablar, many=True)
        return Response(ser.data)
    
    def post(self, request):
        data = MaktabSerializer(data=request.data)
        if data.is_valid():
            data.save()
            return Response(data.data)
        else:
            return Response(data.errors)
        
    def put(self, request, pk=None):
        if pk:
            maktab = Maktab.objects.filter(id=pk).first()
            data = MaktabSerializer(data=request.data)
            if data.is_valid():
                data.save()
                return Response(
                    {
                        'message': 'Maktab updated succesfully',
                        'data': data.data
                    }
                )
            else:
                return Response(data.errors)

        return Response(
            {
                'message': 'Maktab not found'
            }
        )


    def delete(self, request, pk=None):
        try:
            maktab = Maktab.objects.get(id=pk)
            maktab.delete()
            msg = 'Maktab deleted succesfully'
        except:
            msg = 'Maktab not found'
        return Response(
            {
                'message': msg
            }
        )


class OquvchiApiVIew(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request, pk=None):
        print(pk)
        if pk:
            try:
                oquvchi = Oquvchi.objects.get(id=pk)
                ser = OquvchiSerializer(oquvchi)
            except:
                return Response({
                    "message": "Oquvchi not found"
                })
        else:
            oquvchilar = Maktab.objects.all()
            ser = MaktabSerializer(oquvchilar, many=True)
        return Response(ser.data)
    
    def post(self, request):
        data = OquvchiSerializer(data=request.data)
        if data.is_valid():
            data.save()
            return Response(data.data)
        else:
            return Response(data.errors)
        
    def put(self, request, pk=None):
        if pk:
            oquvchi = Oquvchi.objects.filter(id=pk).first()
            data = OquvchiSerializer(data=request.data)
            if data.is_valid():
                data.save()
                return Response(
                    {
                        'message': 'Oquvchi updated succesfully',
                        'data': data.data
                    }
                )
            else:
                return Response(data.errors)

        return Response(
            {
                'message': 'Oquvchi not found'
            }
        )


    def delete(self, request, pk=None):
        try:
            maktab = Oquvchi.objects.get(id=pk)
            maktab.delete()
            msg = 'Oquvchi deleted succesfully'
        except:
            msg = 'Oquvchi not found'
        return Response(
            {
                'message': msg
            }
        )
    

class OqituvchiApiVIew(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request, pk=None):
        print(pk)
        if pk:
            try:
                oqituvchi = Oqituvchi.objects.get(id=pk)
                ser = OqituvchiSerializer(oqituvchi)
            except:
                return Response({
                    "message": "Oqituvchi not found"
                })
        else:
            oqituvchilar = Oqituvchi.objects.all()
            ser = OqituvchiSerializer(oqituvchilar, many=True)
        return Response(ser.data)
    
    def post(self, request):
        data = OqituvchiSerializer(data=request.data)
        if data.is_valid():
            data.save()
            return Response(data.data)
        else:
            return Response(data.errors)
        
    def put(self, request, pk=None):
        if pk:
            oqituvchi = Oqituvchi.objects.filter(id=pk).first()
            data = OqituvchiSerializer(data=request.data)
            if data.is_valid():
                data.save()
                return Response(
                    {
                        'message': 'Oqituvchi updated succesfully',
                        'data': data.data
                    }
                )
            else:
                return Response(data.errors)

        return Response(
            {
                'message': 'Oqituvchi not found'
            }
        )


    def delete(self, request, pk=None):
        try:
            oqituvchi = Oqituvchi.objects.get(id=pk)
            oqituvchi.delete()
            msg = 'Oqituvchi deleted succesfully'
        except:
            msg = 'Oqituvchi not found'
        return Response(
            {
                'message': msg
            }
        )
    

class GuruxApiVIew(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request, pk=None):
        print(pk)
        if pk:
            try:
                gurux = Gurux.objects.get(id=pk)
                ser = GuruxSerializer(gurux)
            except:
                return Response({
                    "message": "Guurux not found"
                })
        else:
            guruxlar = Gurux.objects.all()
            ser = GuruxSerializer(guruxlar, many=True)
        return Response(ser.data)
    
    def post(self, request):
        data = GuruxSerializer(data=request.data)
        if data.is_valid():
            data.save()
            return Response(data.data)
        else:
            return Response(data.errors)
        
    def put(self, request, pk=None):
        if pk:
            gurux = Gurux.objects.filter(id=pk).first()
            data = MaktabSerializer(data=request.data)
            if data.is_valid():
                data.save()
                return Response(
                    {
                        'message': 'Gurux updated succesfully',
                        'data': data.data
                    }
                )
            else:
                return Response(data.errors)

        return Response(
            {
                'message': 'Gurux not found'
            }
        )


    def delete(self, request, pk=None):
        try:
            gurux = Gurux.objects.get(id=pk)
            gurux.delete()
            msg = 'Gurux deleted succesfully'
        except:
            msg = 'Gurux not found'
        return Response(
            {
                'message': msg
            }
        )    