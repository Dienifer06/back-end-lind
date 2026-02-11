from django.urls import path
from .views import *

urlpatterns = [
    path('usuarios/', UsuarioListCreateAPIView.as_view(), name='usuario-list-create'),
    path('usuario/<int:pk>/', UsuarioUpdateDestroyView.as_view()),
    path('user', listar_usuario),

    # IMOVEL 
    path('imovel/', ImovelListCreateAPIView.as_view(), name='imovel-list-create'),
    path('imovel/<int:pk>/', ImovelUpdateDestroyView.as_view()),
    path('imovel/list/', listar_imovel,),

     #  PAGAMENTO 
    path('pagamento/', PagamentoListCreateAPIView.as_view(), name='pagamento-list-create'),
    path('pagamento/<int:pk>/', PagamentoListCreateAPIView.as_view()),
    path('pagamento/list/', listar_Pagamento),


    # CONTRATO
    path('contrato/', ContratoListCreateAPIView.as_view(), name='contrato-list-create'),
    path('contrato/<int:pk>/', ContratoListCreateAPIView.as_view()),
    path('contrato/list/', listar_contrato),
]






    


