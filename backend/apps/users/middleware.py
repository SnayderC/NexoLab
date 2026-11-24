from django.conf import settings
from django.contrib.sessions.middleware import SessionMiddleware

# D-59: cabecera con la llave de la sesión de Django. El frontend la guarda en sessionStorage, que es propio de cada
# pestaña, así que dos pestañas pueden tener sesiones de usuarios distintos (por ejemplo, administrador y técnico).
SESSION_HEADER = 'X-Session-Key'


class TabSessionMiddleware(SessionMiddleware):
    """La sesión de Django de siempre, pero la llave viaja en la cabecera X-Session-Key y no en una cookie.

    La cookie es la misma para todas las pestañas del navegador: con ella, iniciar sesión en una pestaña cambia el
    usuario de las demás. La sesión sigue guardándose en el servidor (django_session), con sus 8 horas, el modo
    técnico (RN-24) y la protección CSRF.
    """

    def process_request(self, request):
        request.session = self.SessionStore(request.headers.get(SESSION_HEADER) or None)

    def process_response(self, request, response):
        response = super().process_response(request, response)
        cookie_name = settings.SESSION_COOKIE_NAME
        # Django pondría la llave en una cookie; aquí no se usa.
        response.cookies.pop(cookie_name, None)
        if cookie_name in request.COOKIES:
            # Cookie que dejó la versión anterior: se borra para que no confunda.
            response.delete_cookie(cookie_name, path=settings.SESSION_COOKIE_PATH,
                                   domain=settings.SESSION_COOKIE_DOMAIN)

        session = getattr(request, 'session', None)
        if session is not None and session.accessed:
            # Llave vigente; vacía si no hay sesión (venció o se cerró) para que el frontend la olvide.
            response[SESSION_HEADER] = '' if session.is_empty() else (session.session_key or '')
        return response
