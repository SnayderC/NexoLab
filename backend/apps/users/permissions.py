from rest_framework.permissions import BasePermission

# RN-24: el modo técnico vive en la sesión, no en la tabla de usuarios.
TECHNICIAN_MODE_KEY = 'technician_mode'


def is_technician_mode(request) -> bool:
    return bool(request.user.is_admin and request.session.get(TECHNICIAN_MODE_KEY))


class IsAdmin(BasePermission):
    """RN-06: un técnico recibe 403."""

    message = 'Esta sección es solo para administradores.'

    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and user.is_admin)


class CanOperateIncidents(BasePermission):
    """RN-24: un administrador solo puede registrar y cerrar con el modo técnico activo."""

    message = 'Activa el modo técnico para registrar o cerrar incidencias.'

    def has_permission(self, request, view):
        user = request.user
        if not (user and user.is_authenticated):
            return False
        return not user.is_admin or is_technician_mode(request)
