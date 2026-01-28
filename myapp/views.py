from rest_framework.views import APIView
from rest_framework.response import Response
from .models import CocaCola
from .serializer import CocaColaSerializer
# Create your views here.

class CocaColaApiView(APIView):

    def get(self, request, pk=None):
        print(pk)
        if pk:
            try: 
                cola = CocaCola.objects.get(id=pk)
                ser = CocaColaSerializer(cola)
            except:
                return Response(
                    {
                        'message': 'Cola not found'
                    }
                )
        else: 
            colas = CocaCola.objects.all()
            ser = CocaColaSerializer(colas, many=True)
        return Response(ser.data)
    

    def post(self, request):
        data = CocaColaSerializer(data=request.data)
        if data.is_valid():
            data.save()
            return Response(data.data)
        else:
            return Response(data.errors)
        


    def put(self, request, pk=None):
        if pk:
            cola = CocaCola.objects.filter(id=pk).first()
            data = CocaColaSerializer(data=request.data)
            if data.is_valid():
                data.save()
                return Response(
                    {
                        'message': "CocaCola updated succesfully",
                        'data': data.data
                    }
                )
            else:
                return Response(data.errors)
        
        return Response(
            {
                'message': 'CocaCola not found'
            }
        )
    
    def delete(self, request, pk=None):
        try:
            cola = CocaCola.objects.get(id=pk)
            cola.delete()
            msg = 'CocaCola deleted succesfully'
        except:
            msg = 'CocaCola not found'
        return Response(
            {
                'message': msg
            }
        )