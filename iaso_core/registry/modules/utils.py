from iaso_core.registry.modules.registry import module_registry


def get_module_choices():
    return ((module.codename, module.name) for module in module_registry)
