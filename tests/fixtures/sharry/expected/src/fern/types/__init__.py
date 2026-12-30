



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .account_detail import AccountDetail
    from .account_light import AccountLight
    from .account_light_list import AccountLightList
    from .account_list import AccountList
    from .alias_change import AliasChange
    from .alias_detail import AliasDetail
    from .alias_id_name import AliasIdName
    from .alias_list import AliasList
    from .app_config import AppConfig
    from .app_config_initial_page import AppConfigInitialPage
    from .auth_result import AuthResult
    from .basic_result import BasicResult
    from .email_info import EmailInfo
    from .id_result import IdResult
    from .invite_result import InviteResult
    from .mail_template import MailTemplate
    from .o_auth_item import OAuthItem
    from .share_detail import ShareDetail
    from .share_file import ShareFile
    from .share_list import ShareList
    from .share_list_item import ShareListItem
    from .share_properties import ShareProperties
    from .share_publish import SharePublish
    from .single_number import SingleNumber
    from .single_string import SingleString
    from .version_info import VersionInfo
_dynamic_imports: typing.Dict[str, str] = {
    "AccountDetail": ".account_detail",
    "AccountLight": ".account_light",
    "AccountLightList": ".account_light_list",
    "AccountList": ".account_list",
    "AliasChange": ".alias_change",
    "AliasDetail": ".alias_detail",
    "AliasIdName": ".alias_id_name",
    "AliasList": ".alias_list",
    "AppConfig": ".app_config",
    "AppConfigInitialPage": ".app_config_initial_page",
    "AuthResult": ".auth_result",
    "BasicResult": ".basic_result",
    "EmailInfo": ".email_info",
    "IdResult": ".id_result",
    "InviteResult": ".invite_result",
    "MailTemplate": ".mail_template",
    "OAuthItem": ".o_auth_item",
    "ShareDetail": ".share_detail",
    "ShareFile": ".share_file",
    "ShareList": ".share_list",
    "ShareListItem": ".share_list_item",
    "ShareProperties": ".share_properties",
    "SharePublish": ".share_publish",
    "SingleNumber": ".single_number",
    "SingleString": ".single_string",
    "VersionInfo": ".version_info",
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
    "AuthResult",
    "BasicResult",
    "EmailInfo",
    "IdResult",
    "InviteResult",
    "MailTemplate",
    "OAuthItem",
    "ShareDetail",
    "ShareFile",
    "ShareList",
    "ShareListItem",
    "ShareProperties",
    "SharePublish",
    "SingleNumber",
    "SingleString",
    "VersionInfo",
]
