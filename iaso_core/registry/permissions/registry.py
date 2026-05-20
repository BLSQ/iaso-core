from django.utils.functional import LazyObject
from .dataclass import IasoModule


class PermissionRegistry:
    def __init__(self):
        self._registry = {}

    def register(self, name, codename, **kwargs):
        self._registry.append(IasoModule(**kwargs))


class PermissionRegistryMain(LazyObject):
    def _setup(self):
        self._wrapped = PermissionRegistry()


permission_registry = PermissionRegistryMain()
