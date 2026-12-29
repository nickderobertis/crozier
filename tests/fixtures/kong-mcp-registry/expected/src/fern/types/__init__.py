



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .argument import Argument
    from .forbidden_error_body import ForbiddenErrorBody
    from .icon import Icon
    from .icon_mime_type import IconMimeType
    from .icon_theme import IconTheme
    from .input import Input
    from .input_format import InputFormat
    from .input_with_variables import InputWithVariables
    from .internal_server_error_body import InternalServerErrorBody
    from .key_value_input import KeyValueInput
    from .local_transport import LocalTransport, LocalTransport_Sse, LocalTransport_Stdio, LocalTransport_StreamableHttp
    from .named_argument import NamedArgument
    from .named_argument_type import NamedArgumentType
    from .not_found_error_body import NotFoundErrorBody
    from .not_implemented_error_body import NotImplementedErrorBody
    from .package import Package
    from .positional_argument import PositionalArgument
    from .remote_transport import RemoteTransport
    from .remote_transport_type import RemoteTransportType
    from .repository import Repository
    from .server_detail import ServerDetail
    from .server_detail_meta import ServerDetailMeta
    from .server_list import ServerList
    from .server_list_metadata import ServerListMetadata
    from .server_response import ServerResponse
    from .server_response_meta import ServerResponseMeta
    from .server_response_meta_io_modelcontextprotocol_registry_official import (
        ServerResponseMetaIoModelcontextprotocolRegistryOfficial,
    )
    from .server_response_meta_io_modelcontextprotocol_registry_official_status import (
        ServerResponseMetaIoModelcontextprotocolRegistryOfficialStatus,
    )
    from .sse_transport import SseTransport
    from .stdio_transport import StdioTransport
    from .streamable_http_transport import StreamableHttpTransport
    from .unauthorized_error_body import UnauthorizedErrorBody
_dynamic_imports: typing.Dict[str, str] = {
    "Argument": ".argument",
    "ForbiddenErrorBody": ".forbidden_error_body",
    "Icon": ".icon",
    "IconMimeType": ".icon_mime_type",
    "IconTheme": ".icon_theme",
    "Input": ".input",
    "InputFormat": ".input_format",
    "InputWithVariables": ".input_with_variables",
    "InternalServerErrorBody": ".internal_server_error_body",
    "KeyValueInput": ".key_value_input",
    "LocalTransport": ".local_transport",
    "LocalTransport_Sse": ".local_transport",
    "LocalTransport_Stdio": ".local_transport",
    "LocalTransport_StreamableHttp": ".local_transport",
    "NamedArgument": ".named_argument",
    "NamedArgumentType": ".named_argument_type",
    "NotFoundErrorBody": ".not_found_error_body",
    "NotImplementedErrorBody": ".not_implemented_error_body",
    "Package": ".package",
    "PositionalArgument": ".positional_argument",
    "RemoteTransport": ".remote_transport",
    "RemoteTransportType": ".remote_transport_type",
    "Repository": ".repository",
    "ServerDetail": ".server_detail",
    "ServerDetailMeta": ".server_detail_meta",
    "ServerList": ".server_list",
    "ServerListMetadata": ".server_list_metadata",
    "ServerResponse": ".server_response",
    "ServerResponseMeta": ".server_response_meta",
    "ServerResponseMetaIoModelcontextprotocolRegistryOfficial": ".server_response_meta_io_modelcontextprotocol_registry_official",
    "ServerResponseMetaIoModelcontextprotocolRegistryOfficialStatus": ".server_response_meta_io_modelcontextprotocol_registry_official_status",
    "SseTransport": ".sse_transport",
    "StdioTransport": ".stdio_transport",
    "StreamableHttpTransport": ".streamable_http_transport",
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
    "Argument",
    "ForbiddenErrorBody",
    "Icon",
    "IconMimeType",
    "IconTheme",
    "Input",
    "InputFormat",
    "InputWithVariables",
    "InternalServerErrorBody",
    "KeyValueInput",
    "LocalTransport",
    "LocalTransport_Sse",
    "LocalTransport_Stdio",
    "LocalTransport_StreamableHttp",
    "NamedArgument",
    "NamedArgumentType",
    "NotFoundErrorBody",
    "NotImplementedErrorBody",
    "Package",
    "PositionalArgument",
    "RemoteTransport",
    "RemoteTransportType",
    "Repository",
    "ServerDetail",
    "ServerDetailMeta",
    "ServerList",
    "ServerListMetadata",
    "ServerResponse",
    "ServerResponseMeta",
    "ServerResponseMetaIoModelcontextprotocolRegistryOfficial",
    "ServerResponseMetaIoModelcontextprotocolRegistryOfficialStatus",
    "SseTransport",
    "StdioTransport",
    "StreamableHttpTransport",
    "UnauthorizedErrorBody",
]
