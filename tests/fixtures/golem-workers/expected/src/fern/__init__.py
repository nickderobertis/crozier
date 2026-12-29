



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AllocationConfig,
        BudgetConfig,
        BudgetScope,
        ClusterOut,
        ClusterState,
        CreateClusterResponse,
        CreateNodeResponse,
        DeleteClusterResponse,
        DeleteNodeResponse,
        GetClusterResponse,
        GetNodeResponse,
        GetProposalsResponse,
        HttpGenericError,
        HttpValidationError,
        ImportableElement,
        ImportableElementOneValue,
        MarketConfig,
        MarketConfigDemand,
        NetworkConfig,
        NodeConfig,
        NodeNetworkConfig,
        NodeOut,
        NodeState,
        PaymentConfig,
        PortAllocationResponse,
        PortConfigResponse,
        PortReleaseResponse,
        PortStatistics,
        PortUseResponse,
        PortsReleasedResponse,
        ProposalOut,
        ProposalOutState,
        ProviderInfoOut,
        ValidationError,
        ValidationErrorLocItem,
    )
    from .errors import ConflictError, NotFoundError, ServerError, UnprocessableEntityError
    from . import clusters, misc, nodes, ports
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AllocationConfig": ".types",
    "AsyncFernApi": ".client",
    "BudgetConfig": ".types",
    "BudgetScope": ".types",
    "ClusterOut": ".types",
    "ClusterState": ".types",
    "ConflictError": ".errors",
    "CreateClusterResponse": ".types",
    "CreateNodeResponse": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "DeleteClusterResponse": ".types",
    "DeleteNodeResponse": ".types",
    "FernApi": ".client",
    "GetClusterResponse": ".types",
    "GetNodeResponse": ".types",
    "GetProposalsResponse": ".types",
    "HttpGenericError": ".types",
    "HttpValidationError": ".types",
    "ImportableElement": ".types",
    "ImportableElementOneValue": ".types",
    "MarketConfig": ".types",
    "MarketConfigDemand": ".types",
    "NetworkConfig": ".types",
    "NodeConfig": ".types",
    "NodeNetworkConfig": ".types",
    "NodeOut": ".types",
    "NodeState": ".types",
    "NotFoundError": ".errors",
    "PaymentConfig": ".types",
    "PortAllocationResponse": ".types",
    "PortConfigResponse": ".types",
    "PortReleaseResponse": ".types",
    "PortStatistics": ".types",
    "PortUseResponse": ".types",
    "PortsReleasedResponse": ".types",
    "ProposalOut": ".types",
    "ProposalOutState": ".types",
    "ProviderInfoOut": ".types",
    "ServerError": ".errors",
    "UnprocessableEntityError": ".errors",
    "ValidationError": ".types",
    "ValidationErrorLocItem": ".types",
    "__version__": ".version",
    "clusters": ".clusters",
    "misc": ".misc",
    "nodes": ".nodes",
    "ports": ".ports",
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
    "AllocationConfig",
    "AsyncFernApi",
    "BudgetConfig",
    "BudgetScope",
    "ClusterOut",
    "ClusterState",
    "ConflictError",
    "CreateClusterResponse",
    "CreateNodeResponse",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "DeleteClusterResponse",
    "DeleteNodeResponse",
    "FernApi",
    "GetClusterResponse",
    "GetNodeResponse",
    "GetProposalsResponse",
    "HttpGenericError",
    "HttpValidationError",
    "ImportableElement",
    "ImportableElementOneValue",
    "MarketConfig",
    "MarketConfigDemand",
    "NetworkConfig",
    "NodeConfig",
    "NodeNetworkConfig",
    "NodeOut",
    "NodeState",
    "NotFoundError",
    "PaymentConfig",
    "PortAllocationResponse",
    "PortConfigResponse",
    "PortReleaseResponse",
    "PortStatistics",
    "PortUseResponse",
    "PortsReleasedResponse",
    "ProposalOut",
    "ProposalOutState",
    "ProviderInfoOut",
    "ServerError",
    "UnprocessableEntityError",
    "ValidationError",
    "ValidationErrorLocItem",
    "__version__",
    "clusters",
    "misc",
    "nodes",
    "ports",
]
