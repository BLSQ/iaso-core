from django.utils.functional import LazyObject
from .dataclass import IasoModule


class ModuleRegistry:
    def __init__(self):
        self._registry = {}

    def register(self, name, codename, **kwargs):
        self._registry.append(IasoModule(**kwargs))

    def __iter__(self):
        return iter(self._registry)


class ModuleRegistryMain(LazyObject):
    def _setup(self):
        self._wrapped = ModuleRegistry()


module_registry = ModuleRegistryMain()
