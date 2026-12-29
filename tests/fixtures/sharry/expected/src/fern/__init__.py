



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AccountDetail,
        AccountLight,
        AccountLightList,
        AccountList,
        AliasChange,
        AliasDetail,
        AliasIdName,
        AliasList,
        AppConfig,
        AppConfigInitialPage,
        AuthResult,
        BasicResult,
        EmailInfo,
        IdResult,
        InviteResult,
        MailTemplate,
        OAuthItem,
        ShareDetail,
        ShareFile,
        ShareList,
        ShareListItem,
        ShareProperties,
        SharePublish,
        SingleNumber,
        SingleString,
        VersionInfo,
    )
    from .errors import ForbiddenError, NotFoundError, UnauthorizedError, UnprocessableEntityError
    from . import (
        account_management,
        alias,
        authentication,
        information,
        mail,
        registration,
        shares,
        shares_public,
        shares_upload,
    )
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AccountDetail": ".types",
    "AccountLight": ".types",
    "AccountLightList": ".types",
    "AccountList": ".types",
    "AliasChange": ".types",
    "AliasDetail": ".types",
    "AliasIdName": ".types",
    "AliasList": ".types",
    "AppConfig": ".types",
    "AppConfigInitialPage": ".types",
    "AsyncFernApi": ".client",
    "AuthResult": ".types",
    "BasicResult": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "EmailInfo": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "IdResult": ".types",
    "InviteResult": ".types",
    "MailTemplate": ".types",
    "NotFoundError": ".errors",
    "OAuthItem": ".types",
    "ShareDetail": ".types",
    "ShareFile": ".types",
    "ShareList": ".types",
    "ShareListItem": ".types",
    "ShareProperties": ".types",
    "SharePublish": ".types",
    "SingleNumber": ".types",
    "SingleString": ".types",
    "UnauthorizedError": ".errors",
    "UnprocessableEntityError": ".errors",
    "VersionInfo": ".types",
    "__version__": ".version",
    "account_management": ".account_management",
    "alias": ".alias",
    "authentication": ".authentication",
    "information": ".information",
    "mail": ".mail",
    "registration": ".registration",
    "shares": ".shares",
    "shares_public": ".shares_public",
    "shares_upload": ".shares_upload",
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
    "AccountDetail",
    "AccountLight",
    "AccountLightList",
    "AccountList",
    "AliasChange",
    "AliasDetail",
    "AliasIdName",
    "AliasList",
    "AppConfig",
    "AppConfigInitialPage",
    "AsyncFernApi",
    "AuthResult",
    "BasicResult",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "EmailInfo",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "IdResult",
    "InviteResult",
    "MailTemplate",
    "NotFoundError",
    "OAuthItem",
    "ShareDetail",
    "ShareFile",
    "ShareList",
    "ShareListItem",
    "ShareProperties",
    "SharePublish",
    "SingleNumber",
    "SingleString",
    "UnauthorizedError",
    "UnprocessableEntityError",
    "VersionInfo",
    "__version__",
    "account_management",
    "alias",
    "authentication",
    "information",
    "mail",
    "registration",
    "shares",
    "shares_public",
    "shares_upload",
]
