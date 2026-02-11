from django.shortcuts import render
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view

from .models import Usuario, Imovel, Contrato, Pagamento
from .serializers import (
    UsuarioSerializer,
    ImovelSerializer,
    ContratoSerializer,
    PagamentoSerializer
)

# # class UsuarioListCreateAPIView(ListCreateAPIView):
#     def get(self, request):
#         usuarios = Usuario.objects.all()  # buscou na tabela usuario 
#         serializer = UsuarioSerializer(usuarios, many=True)  # conversão json
#         return Response(serializer.data)  # mostra os dados

                  #USUARIOS
# ######################### GET E POST 
# class UsuarioListCreateAPIView(ListCreateAPIView): #get e post 
#     queryset = Usuario.objects.all()
#     serializer_class = UsuarioSerializer 

######################### GET E POST  ############# via metodo
@api_view(['Get', 'POST'])
def listar_usuario(request):
    if request.method=='GET': #se o metodo for igual a get 
        queryset = Usuario.objects.all()  #vai na tabela e pega os dados refrencinado os usurarios 
        serializers = UsuarioSerializer(queryset, many=True) # transforma em serializer 
        return Response(serializers.data) #mostra os dados 
    
    elif request.method=='POST':
        serializers=UsuarioSerializer(data = request) #manda os dados para data e trabforma json 
        if serializers.is_valid():
            serializers.save() #salva 
            return Response(serializers.data, status=status.HTTP_201_CREATED)
        
    else:
        return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)

         
# ########################### UPDATE E DELETE
# # class UsuarioDetailView(RetrieveUpdateDestroyAPIView):
#     queryset = Usuario.objects.all()
#     serializer_class = UsuarioSerializer

             
     #IMOVEL 
class ImovelListCreateAPIView(ListCreateAPIView): #get e post 
    queryset = Imovel.objects.all()
    serializer_class = ImovelSerializer 

######################### GET E POST 
@api_view(['GET', 'POST'])
def listar_imovel(request):
    if request.method=='GET':
        queryset = Imovel.objects.all()
        serializer = ImovelSerializer(queryset, many=True)
        return Response(serializer.data)
    
    elif request.method=='POST':
        serializer = ImovelSerializer(data=request.data) 
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

         
########################### UPDATE E DELETE
class ImovelDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Imovel.objects.all()
    serializer_class = ImovelSerializer






###################### CONTRATO


class ContratoListCreateAPIView(ListCreateAPIView): #get e post 
    queryset =  Contrato.objects.all()
    serializer_class =  ContratoSerializer 

######################### GET E POST 
@api_view(['GET', 'POST'])
def listar_contrato(request):
    if request.method=='GET':
        queryset =  Contrato.objects.all()
        serializer =  ContratoSerializer(queryset, many=True)
        return Response(serializer.data)
    
    elif request.method=='POST':
        serializer =  ContratoSerializer(data=request.data) 
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

         
########################### UPDATE E DELETE
class  ContratoDetailView(RetrieveUpdateDestroyAPIView):
    queryset =  Contrato.objects.all()
    serializer_class =  ContratoSerializer




################################ PAGAMENTO 
class PagamentoListCreateAPIView(ListCreateAPIView): #get e post 
    queryset =  Pagamento.objects.all()
    serializer_class = PagamentoSerializer 

######################### GET E POST 
@api_view(['GET', 'POST'])
def listar_Pagamento(request):
    if request.method=='GET':
        queryset =  Pagamento.objects.all()
        serializer =  PagamentoSerializer(queryset, many=True)
        return Response(serializer.data)
    
    elif request.method=='POST':
        serializer =  PagamentoSerializer(data=request.data) 
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

         
########################### UPDATE E DELETE
class PagamentoDetailView(RetrieveUpdateDestroyAPIView):
    queryset =  Pagamento.objects.all()
    serializer_class =  PagamentoSerializer


############################# via APIViwe ####################################
class UsuarioListCreateAPIView(APIView):

    def get(self,request):
        usuario = Usuario.objects.all()
        serializer = UsuarioSerializer(usuario, many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer = UsuarioSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)
    


class UsuarioDetailView(APIView):

    def get_object(self,pk):
        return Usuario.objects.get(pk=pk)
    
    def get(self,request,pk):
        usuario = self.get_object(pk)
        serializer = UsuarioSerializer(usuario)
        return Response (serializer.data)
