from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional
from django_stubs_ext import StrOrPromise
from iaso_core.registry.modules.dataclass import IasoModule


@dataclass
class IasoPermission(ABC):
    """
    Represents a permission in IASO.
    This model should not be instantiated, but rather inherited by other dataclasses.
    """

    codename: str
    label: StrOrPromise  # For translation purposes
    module: Optional[IasoModule] = None
    ui_group: Optional[str] = None  # Represents a permission group in the web interface
    ui_category: Optional[str] = (
        None  # Represents a category whenever there are read/write/admin/non-admin/... permissions
    )
    ui_type_in_category: Optional[str] = None  # Represents a type in the category, e.g. "read", "write", "admin"...
    ui_order_in_category: Optional[int] = (
        None  # Represents the order of the permission in its category (1 = lowest permissions)
    )

    def __post_init__(self):
        if self.module:
            self.module.add_permission(self)

    def __str__(self):
        return self.codename

    @abstractmethod
    def full_name(self):
        """
        Returns the full name of the permission, which is the codename prefixed with its application name ("<app_label>.<permission_codename>").
        This method should be called whenever you use any function that checks for permissions
        (e.g. HasPermission() in the API).
        """
        NotImplementedError("Subclasses must implement full_name method")

    def model_permission(self) -> tuple[str, StrOrPromise]:
        """
        Returns the permission name and label.
        This method should be used when you define the list of permissions inside
        the `Meta.permissions` attribute of a class.
        """
        return self.codename, self.label


@dataclass
class CorePermission(IasoPermission):
    """
    Represents a core IASO permission.
    """

    def full_name(self) -> str:
        return f"iaso.{self.codename}"
