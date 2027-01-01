



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .acceptable_usage_dto import AcceptableUsageDto
    from .acl_dto import AclDto
    from .bad_request_error_body import BadRequestErrorBody
    from .contact_dto import ContactDto
    from .dataspace_dto import DataspaceDto
    from .forbidden_error_body import ForbiddenErrorBody
    from .internal_server_error_body import InternalServerErrorBody
    from .legaltags_dto import LegaltagsDto
    from .not_acceptable_error_body import NotAcceptableErrorBody
    from .not_found_error_body import NotFoundErrorBody
    from .technical_assurance_dto import TechnicalAssuranceDto
    from .too_many_requests_error_body import TooManyRequestsErrorBody
    from .unauthorized_error_body import UnauthorizedErrorBody
_dynamic_imports: typing.Dict[str, str] = {
    "AcceptableUsageDto": ".acceptable_usage_dto",
    "AclDto": ".acl_dto",
    "BadRequestErrorBody": ".bad_request_error_body",
    "ContactDto": ".contact_dto",
    "DataspaceDto": ".dataspace_dto",
    "ForbiddenErrorBody": ".forbidden_error_body",
    "InternalServerErrorBody": ".internal_server_error_body",
    "LegaltagsDto": ".legaltags_dto",
    "NotAcceptableErrorBody": ".not_acceptable_error_body",
    "NotFoundErrorBody": ".not_found_error_body",
    "TechnicalAssuranceDto": ".technical_assurance_dto",
    "TooManyRequestsErrorBody": ".too_many_requests_error_body",
    "UnauthorizedErrorBody": ".unauthorized_error_body",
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
    "AcceptableUsageDto",
    "AclDto",
    "BadRequestErrorBody",
    "ContactDto",
    "DataspaceDto",
    "ForbiddenErrorBody",
    "InternalServerErrorBody",
    "LegaltagsDto",
    "NotAcceptableErrorBody",
    "NotFoundErrorBody",
    "TechnicalAssuranceDto",
    "TooManyRequestsErrorBody",
    "UnauthorizedErrorBody",
]
