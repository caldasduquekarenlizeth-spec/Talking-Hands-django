from django.shortcuts import redirect


class RedirigirAutenticadosMiddleware:
    """
    Si el usuario ya inició sesión e intenta entrar a rutas públicas de acceso
    (inicio, login, registro o recuperación de contraseña), lo redirige a su dashboard.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            ruta = request.path

            es_ruta_publica = (
                ruta == '/'
                or ruta.startswith('/login')
                or ruta.startswith('/registro')
                or ruta.startswith('/recuperar-contrasena')
            )

            if es_ruta_publica:
                if self._es_admin(request.user):
                    return redirect('dashboard')  # Cambia a 'panel_admin' si ese es el name en tu urls.py
                return redirect('dashboard_aprendiz') # Si no es admin lo redirige al dashboard aprendiz

        return self.get_response(request)

    def _es_admin(self, user):
        perfil = getattr(user, 'perfil', None)
        return (
            user.is_superuser
            or user.is_staff
            or user.groups.filter(name='Administrador').exists()
            or (perfil is not None and perfil.rol == 'ADMIN')
        )