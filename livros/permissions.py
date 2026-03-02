from rest_framework import permissions

class donoOuApenasLeitura (permissions.BasePermission):
    #Permissão: qualquer um lê, mas apenas o dono do objeto pode deletar/editar
    def has_object_permission(self, request, view, obj):
        #Leitura liberada para qualquer um(GET, HEAD, OPTIONS)
        if request.method in permissions.SAFE_METHODS:
            return True
        
        #escrita/delete liberada apenas se o usuario logado for o 'dono' (obj.usuario)
        return obj.usuario == request.user 
    
    #(or request.user.is_superuser)