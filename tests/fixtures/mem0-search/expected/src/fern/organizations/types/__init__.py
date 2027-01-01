



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .add_organization_member_response import AddOrganizationMemberResponse
    from .create_organization_response import CreateOrganizationResponse
    from .delete_organization_response import DeleteOrganizationResponse
    from .get_organization_members_response import GetOrganizationMembersResponse
    from .get_organization_members_response_members_item import GetOrganizationMembersResponseMembersItem
    from .get_organization_response import GetOrganizationResponse
    from .organizations_read_response_item import OrganizationsReadResponseItem
    from .remove_organization_member_response import RemoveOrganizationMemberResponse
    from .update_organization_member_role_response import UpdateOrganizationMemberRoleResponse
_dynamic_imports: typing.Dict[str, str] = {
    "AddOrganizationMemberResponse": ".add_organization_member_response",
    "CreateOrganizationResponse": ".create_organization_response",
    "DeleteOrganizationResponse": ".delete_organization_response",
    "GetOrganizationMembersResponse": ".get_organization_members_response",
    "GetOrganizationMembersResponseMembersItem": ".get_organization_members_response_members_item",
    "GetOrganizationResponse": ".get_organization_response",
    "OrganizationsReadResponseItem": ".organizations_read_response_item",
    "RemoveOrganizationMemberResponse": ".remove_organization_member_response",
    "UpdateOrganizationMemberRoleResponse": ".update_organization_member_role_response",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "AddOrganizationMemberResponse",
    "CreateOrganizationResponse",
    "DeleteOrganizationResponse",
    "GetOrganizationMembersResponse",
    "GetOrganizationMembersResponseMembersItem",
    "GetOrganizationResponse",
    "OrganizationsReadResponseItem",
    "RemoveOrganizationMemberResponse",
    "UpdateOrganizationMemberRoleResponse",
]
