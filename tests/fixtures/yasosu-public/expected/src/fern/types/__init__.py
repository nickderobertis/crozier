



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .content_type import ContentType
    from .create_paste_response import CreatePasteResponse
    from .detailed_error_item import DetailedErrorItem
    from .get_paste_model import GetPasteModel
    from .get_profile_response import GetProfileResponse
    from .limits_response import LimitsResponse
    from .paste_user_permission import PasteUserPermission
    from .pastes_limit import PastesLimit
    from .pastes_list_response import PastesListResponse
    from .problem_details_response import ProblemDetailsResponse
    from .rate_limit_error import RateLimitError
    from .rate_limit_error_title import RateLimitErrorTitle
    from .session_type import SessionType
    from .text_content_type import TextContentType
    from .user_role import UserRole
_dynamic_imports: typing.Dict[str, str] = {
    "ContentType": ".content_type",
    "CreatePasteResponse": ".create_paste_response",
    "DetailedErrorItem": ".detailed_error_item",
    "GetPasteModel": ".get_paste_model",
    "GetProfileResponse": ".get_profile_response",
    "LimitsResponse": ".limits_response",
    "PasteUserPermission": ".paste_user_permission",
    "PastesLimit": ".pastes_limit",
    "PastesListResponse": ".pastes_list_response",
    "ProblemDetailsResponse": ".problem_details_response",
    "RateLimitError": ".rate_limit_error",
    "RateLimitErrorTitle": ".rate_limit_error_title",
    "SessionType": ".session_type",
    "TextContentType": ".text_content_type",
    "UserRole": ".user_role",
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
    "ContentType",
    "CreatePasteResponse",
    "DetailedErrorItem",
    "GetPasteModel",
    "GetProfileResponse",
    "LimitsResponse",
    "PasteUserPermission",
    "PastesLimit",
    "PastesListResponse",
    "ProblemDetailsResponse",
    "RateLimitError",
    "RateLimitErrorTitle",
    "SessionType",
    "TextContentType",
    "UserRole",
]
