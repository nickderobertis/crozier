



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        Argument,
        ForbiddenErrorBody,
        Icon,
        IconMimeType,
        IconTheme,
        Input,
        InputFormat,
        InputWithVariables,
        InternalServerErrorBody,
        KeyValueInput,
        LocalTransport,
        LocalTransport_Sse,
        LocalTransport_Stdio,
        LocalTransport_StreamableHttp,
        NamedArgument,
        NamedArgumentType,
        NotFoundErrorBody,
        NotImplementedErrorBody,
        Package,
        PositionalArgument,
        RemoteTransport,
        RemoteTransportType,
        Repository,
        ServerDetail,
        ServerDetailMeta,
        ServerList,
        ServerListMetadata,
        ServerResponse,
        ServerResponseMeta,
        ServerResponseMetaIoModelcontextprotocolRegistryOfficial,
        ServerResponseMetaIoModelcontextprotocolRegistryOfficialStatus,
        SseTransport,
        StdioTransport,
        StreamableHttpTransport,
        UnauthorizedErrorBody,
    )
    from .errors import ForbiddenError, InternalServerError, NotFoundError, NotImplementedError, UnauthorizedError
    from . import publish, servers
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "Argument": ".types",
    "AsyncFernApi": ".client",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "FernApi": ".client",
    "ForbiddenError": ".errors",
    "ForbiddenErrorBody": ".types",
    "Icon": ".types",
    "IconMimeType": ".types",
    "IconTheme": ".types",
    "Input": ".types",
    "InputFormat": ".types",
    "InputWithVariables": ".types",
    "InternalServerError": ".errors",
    "InternalServerErrorBody": ".types",
    "KeyValueInput": ".types",
    "LocalTransport": ".types",
    "LocalTransport_Sse": ".types",
    "LocalTransport_Stdio": ".types",
    "LocalTransport_StreamableHttp": ".types",
    "NamedArgument": ".types",
    "NamedArgumentType": ".types",
    "NotFoundError": ".errors",
    "NotFoundErrorBody": ".types",
    "NotImplementedError": ".errors",
    "NotImplementedErrorBody": ".types",
    "Package": ".types",
    "PositionalArgument": ".types",
    "RemoteTransport": ".types",
    "RemoteTransportType": ".types",
    "Repository": ".types",
    "ServerDetail": ".types",
    "ServerDetailMeta": ".types",
    "ServerList": ".types",
    "ServerListMetadata": ".types",
    "ServerResponse": ".types",
    "ServerResponseMeta": ".types",
    "ServerResponseMetaIoModelcontextprotocolRegistryOfficial": ".types",
    "ServerResponseMetaIoModelcontextprotocolRegistryOfficialStatus": ".types",
    "SseTransport": ".types",
    "StdioTransport": ".types",
    "StreamableHttpTransport": ".types",
    "UnauthorizedError": ".errors",
    "UnauthorizedErrorBody": ".types",
    "__version__": ".version",
    "publish": ".publish",
    "servers": ".servers",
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
    "AsyncFernApi",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "FernApi",
    "ForbiddenError",
    "ForbiddenErrorBody",
    "Icon",
    "IconMimeType",
    "IconTheme",
    "Input",
    "InputFormat",
    "InputWithVariables",
    "InternalServerError",
    "InternalServerErrorBody",
    "KeyValueInput",
    "LocalTransport",
    "LocalTransport_Sse",
    "LocalTransport_Stdio",
    "LocalTransport_StreamableHttp",
    "NamedArgument",
    "NamedArgumentType",
    "NotFoundError",
    "NotFoundErrorBody",
    "NotImplementedError",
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
    "UnauthorizedError",
    "UnauthorizedErrorBody",
    "__version__",
    "publish",
    "servers",
]
