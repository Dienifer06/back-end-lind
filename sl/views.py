from django.shortcuts import render
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .filters import *
from django_filters.rest_framework import DjangoFilterBackend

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
# class ImovelListCreateAPIView(ListCreateAPIView): #get e post 
#     queryset = Imovel.objects.all()
#     serializer_class = ImovelSerializer 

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

         
# ########################### UPDATE E DELETE
# class ImovelDetailView(RetrieveUpdateDestroyAPIView):
#     queryset = Imovel.objects.all()
#     serializer_class = ImovelSerializer






###################### CONTRATO


# class ContratoListCreateAPIView(ListCreateAPIView): #get e post 
#     queryset =  Contrato.objects.all()
#     serializer_class =  ContratoSerializer 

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

         
# ########################### UPDATE E DELETE
# class  ContratoDetailView(RetrieveUpdateDestroyAPIView):
#     queryset =  Contrato.objects.all()
#     serializer_class =  ContratoSerializer




# ################################ PAGAMENTO 
# class PagamentoListCreateAPIView(ListCreateAPIView): #get e post 
#     queryset =  Pagamento.objects.all()
#     serializer_class = PagamentoSerializer 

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

         
# ########################### UPDATE E DELETE
# class PagamentoDetailView(RetrieveUpdateDestroyAPIView):
#     queryset =  Pagamento.objects.all()
#     serializer_class =  PagamentoSerializer


# ############################# via APIViwe ####################################
# class UsuarioListCreateAPIView(APIView):

#     def get(self,request):
#         usuario = Usuario.objects.all()
#         serializer = UsuarioSerializer(usuario, many=True)
#         return Response(serializer.data)
    
#     def post(self,request):
#         serializer = UsuarioSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)
    


# class UsuarioDetailView(APIView): #put e delete

#     def get_object(self,pk):
#         return Usuario.objects.get(pk=pk)
    
#     def get(self,request,pk):
#         usuario = self.get_object(pk)
#         serializer = UsuarioSerializer(usuario)
#         return Response (serializer.data)
    
#     def delete(self,request,pk):
#         usuario = self.get_object(pk)
#         usuario.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
    
#     def put(self, request, pk):
#         usuario = self.get_object(pk)
#         serializer = UsuarioSerializer(usuario, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    



# ##############################  IMOVEL

# class ImovelListCreateAPIView(APIView):

#     def get(self,request):
#         imovel = Imovel.objects.all()
#         serializer = ImovelSerializer(imovel, many=True) 
#         return Response(serializer.data)
    
#     def post(self,request):
#         serializer = ImovelSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)
    


# class ImovelDetailView(APIView): #put e delete

#     def get_object(self,pk):
#         return Imovel.objects.get(pk=pk)
    
#     def get(self,request,pk):
#         Imovel = self.get_object(pk)
#         serializer = ImovelSerializer(Imovel)
#         return Response (serializer.data)
    
#     def delete(self,request,pk):
#         Imovel = self.get_object(pk)
#         Imovel.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
    
#     def put(self, request, pk):
#         Imovel = self.get_object(pk)
#         serializer = ImovelSerializer(Imovel, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    


# ##################### PAGAMENTOS ###########
# class PagamentoListCreateAPIView(APIView):

#     def get(self,request):
#         pagamento = Pagamento.objects.all()
#         serializer = PagamentoSerializer(pagamento, many=True)
#         return Response(serializer.data)
    
#     def post(self,request):
#         serializer = PagamentoSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)
    


# class PagamentoDetailView(APIView): #put e delete

#     def get_object(self,pk):
#         return Pagamento.objects.get(pk=pk)
    
#     def get(self,request,pk):
#         Pagamento = self.get_object(pk)
#         serializer = PagamentoSerializer(Pagamento)
#         return Response (serializer.data)
    
#     def delete(self,request,pk):
#         Pagamento = self.get_object(pk)
#         Pagamento.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
    
#     def put(self, request, pk):
#         pagamento = self.get_object(pk)
#         serializer = PagamentoSerializer(pagamento, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



# ################################# CONTRATO ############
# class ContratoListCreateAPIView(APIView):

#     def get(self,request):
#         contrato = Contrato.objects.all()
#         serializer = ContratoSerializer(contrato, many=True)
#         return Response(serializer.data)
    
#     def post(self,request):
#         serializer = ContratoSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)
    


# class ContratoDetailView(APIView): #put e delete

#     def get_object(self,pk):
#         return Contrato.objects.get(pk=pk)
    
#     def get(self,request,pk):
#         contrato = self.get_object(pk)
#         serializer = ContratoSerializer(Contrato)
#         return Response (serializer.data)
    
#     def delete(self,request,pk):
#         contrato = self.get_object(pk)
#         Contrato.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
    
#     def put(self, request, pk):
#         contrato = self.get_object(pk)
#         serializer = UsuarioSerializer(contrato, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    


######################## model viweSET ########################################

# class UsuarioViewSet(ModelViewSet):
#     queryset = Usuario.objects.all() 
#     serializer_class = UsuarioSerializer
#     permission_classes = [IsAuthenticated]

# class ImovelViewSet(ModelViewSet):
#     queryset = Imovel.objects.all()
#     serializer_class = ImovelSerializer

# class PagamentoViewSet(ModelViewSet):
#     queryset = Pagamento.objects.all()
#     serializer_class = PagamentoSerializer

# class ContratoViewSet(ModelViewSet):
#     queryset = Contrato.objects.all()
#     serializer_class = ContratoSerializer



class UsuarioViewSet(ModelViewSet):
    queryset = Usuario.objects.all() 
    serializer_class = UsuarioSerializer
    # permission_classes = [IsAuthenticated]
    # def get_queryset(self):
    #     tipo = self.request.query_params.get('tipo') #query_params específico para bsucar filtros 
    #     if tipo:
    #         self.queryset = self.queryset.filter(tipo=tipo)
    #     return super().get_queryset()

    filter_backends = [DjangoFilterBackend]
    filterset_class = UsuarioFilter

class ImovelViewSet(ModelViewSet):
    queryset = Imovel.objects.all()
    serializer_class = ImovelSerializer


     
    filter_backends = [DjangoFilterBackend]
    filterset_class = ImovelFilter
    # def get_queryset(self):
    #     queryset = super().get_queryset()  # pega todos os imóveis
    #     tipo = self.request.query_params.get('tipo')
    #     status = self.request.query_params.get('status')

    #     if tipo:
    #         queryset = queryset.filter(tipo=tipo)
    #     if status:
    #         queryset = queryset.filter(status=status)

    #     return queryset

class PagamentoViewSet(ModelViewSet):
    queryset = Pagamento.objects.all()
    serializer_class = PagamentoSerializer

     
    filter_backends = [DjangoFilterBackend]
    filterset_class = PagamentoFilter

class ContratoViewSet(ModelViewSet):
    queryset = Contrato.objects.all()
    serializer_class = ContratoSerializer

    filter_backends = [DjangoFilterBackend]
    filterset_class = ContratoFilter


