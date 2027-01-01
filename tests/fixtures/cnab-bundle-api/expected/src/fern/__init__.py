



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        Action,
        Bundle,
        BundleListResponse,
        BundleOutput,
        BundleSchemaVersion,
        Claim,
        ClaimListResponse,
        ClaimResult,
        ClaimResultListResponse,
        ClaimResultOutput,
        ClaimResultStatus,
        Credential,
        Definition,
        Dependencies,
        Dependency,
        DependencyVersion,
        Error,
        Image,
        InvocationImage,
        Maintainer,
        Parameter,
        ParameterDestination,
        ParameterSource,
        ParameterSourceOutput,
        ParameterSourcePriorityItem,
        ParameterSourceSources,
        ParameterSources,
        RelocationMapping,
        SimpleType,
        Status,
        StatusComponent,
        StatusListResponse,
    )
    from .errors import BadRequestError, ConflictError, InternalServerError, NotFoundError
    from . import bundles, claim_results, claims, status
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "Action": ".types",
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "Bundle": ".types",
    "BundleListResponse": ".types",
    "BundleOutput": ".types",
    "BundleSchemaVersion": ".types",
    "Claim": ".types",
    "ClaimListResponse": ".types",
    "ClaimResult": ".types",
    "ClaimResultListResponse": ".types",
    "ClaimResultOutput": ".types",
    "ClaimResultStatus": ".types",
    "ConflictError": ".errors",
    "Credential": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "Definition": ".types",
    "Dependencies": ".types",
    "Dependency": ".types",
    "DependencyVersion": ".types",
    "Error": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "Image": ".types",
    "InternalServerError": ".errors",
    "InvocationImage": ".types",
    "Maintainer": ".types",
    "NotFoundError": ".errors",
    "Parameter": ".types",
    "ParameterDestination": ".types",
    "ParameterSource": ".types",
    "ParameterSourceOutput": ".types",
    "ParameterSourcePriorityItem": ".types",
    "ParameterSourceSources": ".types",
    "ParameterSources": ".types",
    "RelocationMapping": ".types",
    "SimpleType": ".types",
    "Status": ".types",
    "StatusComponent": ".types",
    "StatusListResponse": ".types",
    "__version__": ".version",
    "bundles": ".bundles",
    "claim_results": ".claim_results",
    "claims": ".claims",
    "status": ".status",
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
    "Action",
    "AsyncFernApi",
    "BadRequestError",
    "Bundle",
    "BundleListResponse",
    "BundleOutput",
    "BundleSchemaVersion",
    "Claim",
    "ClaimListResponse",
    "ClaimResult",
    "ClaimResultListResponse",
    "ClaimResultOutput",
    "ClaimResultStatus",
    "ConflictError",
    "Credential",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "Definition",
    "Dependencies",
    "Dependency",
    "DependencyVersion",
    "Error",
    "FernApi",
    "FernApiEnvironment",
    "Image",
    "InternalServerError",
    "InvocationImage",
    "Maintainer",
    "NotFoundError",
    "Parameter",
    "ParameterDestination",
    "ParameterSource",
    "ParameterSourceOutput",
    "ParameterSourcePriorityItem",
    "ParameterSourceSources",
    "ParameterSources",
    "RelocationMapping",
    "SimpleType",
    "Status",
    "StatusComponent",
    "StatusListResponse",
    "__version__",
    "bundles",
    "claim_results",
    "claims",
    "status",
]
