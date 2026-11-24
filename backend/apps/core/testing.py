"""Cliente de pruebas que maneja la sesión como el frontend (D-59): la llave en la cabecera X-Session-Key."""

from django.conf import settings
from rest_framework import test


class TabSessionClient(test.APIClient):
    """Como una pestaña del navegador: guarda la llave que devuelve el backend y la envía en cada petición."""

    def _remember(self, key):
        if key:
            self.defaults['HTTP_X_SESSION_KEY'] = key
        else:
            self.defaults.pop('HTTP_X_SESSION_KEY', None)

    def request(self, **kwargs):
        response = super().request(**kwargs)
        key = response.headers.get('X-Session-Key')
        if key is not None:
            self._remember(key)
        return response

    def _login(self, user, backend=None):
        # force_login crea la sesión y deja la llave en una cookie; se pasa a la cabecera.
        super()._login(user, backend)
        self._remember(self.cookies.pop(settings.SESSION_COOKIE_NAME).value)

    def logout(self):
        super().logout()
        self._remember(None)


class APITestCase(test.APITestCase):
    client_class = TabSessionClient
