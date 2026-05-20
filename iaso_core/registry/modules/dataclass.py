from dataclasses import dataclass, field


@dataclass
class IasoModule:
    """
    Represents a module in the IASO system.
    """

    name: str
    codename: str
    fr_name: str
    permissions: list = field(default_factory=list)

    def add_permission(self, permission):
        self.permissions.append(permission)

    def __str__(self):
        return self.codename
