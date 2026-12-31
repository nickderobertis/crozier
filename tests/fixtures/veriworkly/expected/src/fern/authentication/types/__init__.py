



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_session_response import GetSessionResponse
    from .send_otp_request_type import SendOtpRequestType
    from .send_otp_response import SendOtpResponse
    from .sign_out_response import SignOutResponse
    from .verify_otp_response import VerifyOtpResponse
_dynamic_imports: typing.Dict[str, str] = {
    "GetSessionResponse": ".get_session_response",
    "SendOtpRequestType": ".send_otp_request_type",
    "SendOtpResponse": ".send_otp_response",
    "SignOutResponse": ".sign_out_response",
    "VerifyOtpResponse": ".verify_otp_response",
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


__all__ = ["GetSessionResponse", "SendOtpRequestType", "SendOtpResponse", "SignOutResponse", "VerifyOtpResponse"]
