



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .login_request_mode import LoginRequestMode
    from .login_response import LoginResponse
    from .login_response_data import LoginResponseData
    from .logout_request_mode import LogoutRequestMode
    from .oauth_provider_response import OauthProviderResponse
    from .oauth_provider_response_data import OauthProviderResponseData
    from .oauth_response import OauthResponse
    from .refresh_request_mode import RefreshRequestMode
    from .refresh_response import RefreshResponse
    from .refresh_response_data import RefreshResponseData
_dynamic_imports: typing.Dict[str, str] = {
    "LoginRequestMode": ".login_request_mode",
    "LoginResponse": ".login_response",
    "LoginResponseData": ".login_response_data",
    "LogoutRequestMode": ".logout_request_mode",
    "OauthProviderResponse": ".oauth_provider_response",
    "OauthProviderResponseData": ".oauth_provider_response_data",
    "OauthResponse": ".oauth_response",
    "RefreshRequestMode": ".refresh_request_mode",
    "RefreshResponse": ".refresh_response",
    "RefreshResponseData": ".refresh_response_data",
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
    "LoginRequestMode",
    "LoginResponse",
    "LoginResponseData",
    "LogoutRequestMode",
    "OauthProviderResponse",
    "OauthProviderResponseData",
    "OauthResponse",
    "RefreshRequestMode",
    "RefreshResponse",
    "RefreshResponseData",
]
