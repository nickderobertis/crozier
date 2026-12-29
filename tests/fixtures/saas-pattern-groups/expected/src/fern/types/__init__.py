



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .action_context import ActionContext
    from .authorization_failed import AuthorizationFailed
    from .authorization_failed_reason import AuthorizationFailedReason
    from .authorization_failed_reason_eight import AuthorizationFailedReasonEight
    from .authorization_failed_reason_eighteen import AuthorizationFailedReasonEighteen
    from .authorization_failed_reason_eleven import AuthorizationFailedReasonEleven
    from .authorization_failed_reason_fifteen import AuthorizationFailedReasonFifteen
    from .authorization_failed_reason_five import AuthorizationFailedReasonFive
    from .authorization_failed_reason_four import AuthorizationFailedReasonFour
    from .authorization_failed_reason_fourteen import AuthorizationFailedReasonFourteen
    from .authorization_failed_reason_nine import AuthorizationFailedReasonNine
    from .authorization_failed_reason_one import AuthorizationFailedReasonOne
    from .authorization_failed_reason_seven import AuthorizationFailedReasonSeven
    from .authorization_failed_reason_seventeen import AuthorizationFailedReasonSeventeen
    from .authorization_failed_reason_six import AuthorizationFailedReasonSix
    from .authorization_failed_reason_sixteen import AuthorizationFailedReasonSixteen
    from .authorization_failed_reason_ten import AuthorizationFailedReasonTen
    from .authorization_failed_reason_thirteen import AuthorizationFailedReasonThirteen
    from .authorization_failed_reason_three import AuthorizationFailedReasonThree
    from .authorization_failed_reason_twelve import AuthorizationFailedReasonTwelve
    from .authorization_failed_reason_two import AuthorizationFailedReasonTwo
    from .authorization_failed_reason_zero import AuthorizationFailedReasonZero
    from .authorization_failed_tag import AuthorizationFailedTag
    from .bad_request import BadRequest
    from .bad_request_error_body import BadRequestErrorBody
    from .date import Date
    from .http_api_decode_error import HttpApiDecodeError
    from .http_api_decode_error_tag import HttpApiDecodeErrorTag
    from .issue import Issue
    from .issue_tag import IssueTag
    from .property_key import PropertyKey
    from .property_key_tag import PropertyKeyTag
    from .property_key_tag_tag import PropertyKeyTagTag
    from .unauthorized import Unauthorized
    from .unauthorized_error_body import UnauthorizedErrorBody
_dynamic_imports: typing.Dict[str, str] = {
    "ActionContext": ".action_context",
    "AuthorizationFailed": ".authorization_failed",
    "AuthorizationFailedReason": ".authorization_failed_reason",
    "AuthorizationFailedReasonEight": ".authorization_failed_reason_eight",
    "AuthorizationFailedReasonEighteen": ".authorization_failed_reason_eighteen",
    "AuthorizationFailedReasonEleven": ".authorization_failed_reason_eleven",
    "AuthorizationFailedReasonFifteen": ".authorization_failed_reason_fifteen",
    "AuthorizationFailedReasonFive": ".authorization_failed_reason_five",
    "AuthorizationFailedReasonFour": ".authorization_failed_reason_four",
    "AuthorizationFailedReasonFourteen": ".authorization_failed_reason_fourteen",
    "AuthorizationFailedReasonNine": ".authorization_failed_reason_nine",
    "AuthorizationFailedReasonOne": ".authorization_failed_reason_one",
    "AuthorizationFailedReasonSeven": ".authorization_failed_reason_seven",
    "AuthorizationFailedReasonSeventeen": ".authorization_failed_reason_seventeen",
    "AuthorizationFailedReasonSix": ".authorization_failed_reason_six",
    "AuthorizationFailedReasonSixteen": ".authorization_failed_reason_sixteen",
    "AuthorizationFailedReasonTen": ".authorization_failed_reason_ten",
    "AuthorizationFailedReasonThirteen": ".authorization_failed_reason_thirteen",
    "AuthorizationFailedReasonThree": ".authorization_failed_reason_three",
    "AuthorizationFailedReasonTwelve": ".authorization_failed_reason_twelve",
    "AuthorizationFailedReasonTwo": ".authorization_failed_reason_two",
    "AuthorizationFailedReasonZero": ".authorization_failed_reason_zero",
    "AuthorizationFailedTag": ".authorization_failed_tag",
    "BadRequest": ".bad_request",
    "BadRequestErrorBody": ".bad_request_error_body",
    "Date": ".date",
    "HttpApiDecodeError": ".http_api_decode_error",
    "HttpApiDecodeErrorTag": ".http_api_decode_error_tag",
    "Issue": ".issue",
    "IssueTag": ".issue_tag",
    "PropertyKey": ".property_key",
    "PropertyKeyTag": ".property_key_tag",
    "PropertyKeyTagTag": ".property_key_tag_tag",
    "Unauthorized": ".unauthorized",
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
    "ActionContext",
    "AuthorizationFailed",
    "AuthorizationFailedReason",
    "AuthorizationFailedReasonEight",
    "AuthorizationFailedReasonEighteen",
    "AuthorizationFailedReasonEleven",
    "AuthorizationFailedReasonFifteen",
    "AuthorizationFailedReasonFive",
    "AuthorizationFailedReasonFour",
    "AuthorizationFailedReasonFourteen",
    "AuthorizationFailedReasonNine",
    "AuthorizationFailedReasonOne",
    "AuthorizationFailedReasonSeven",
    "AuthorizationFailedReasonSeventeen",
    "AuthorizationFailedReasonSix",
    "AuthorizationFailedReasonSixteen",
    "AuthorizationFailedReasonTen",
    "AuthorizationFailedReasonThirteen",
    "AuthorizationFailedReasonThree",
    "AuthorizationFailedReasonTwelve",
    "AuthorizationFailedReasonTwo",
    "AuthorizationFailedReasonZero",
    "AuthorizationFailedTag",
    "BadRequest",
    "BadRequestErrorBody",
    "Date",
    "HttpApiDecodeError",
    "HttpApiDecodeErrorTag",
    "Issue",
    "IssueTag",
    "PropertyKey",
    "PropertyKeyTag",
    "PropertyKeyTagTag",
    "Unauthorized",
    "UnauthorizedErrorBody",
]
