



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .allocation_config import AllocationConfig
    from .budget_config import BudgetConfig
    from .budget_scope import BudgetScope
    from .cluster_out import ClusterOut
    from .cluster_state import ClusterState
    from .create_cluster_response import CreateClusterResponse
    from .create_node_response import CreateNodeResponse
    from .delete_cluster_response import DeleteClusterResponse
    from .delete_node_response import DeleteNodeResponse
    from .get_cluster_response import GetClusterResponse
    from .get_node_response import GetNodeResponse
    from .get_proposals_response import GetProposalsResponse
    from .http_generic_error import HttpGenericError
    from .http_validation_error import HttpValidationError
    from .importable_element import ImportableElement
    from .importable_element_one_value import ImportableElementOneValue
    from .market_config import MarketConfig
    from .market_config_demand import MarketConfigDemand
    from .network_config import NetworkConfig
    from .node_config import NodeConfig
    from .node_network_config import NodeNetworkConfig
    from .node_out import NodeOut
    from .node_state import NodeState
    from .payment_config import PaymentConfig
    from .port_allocation_response import PortAllocationResponse
    from .port_config_response import PortConfigResponse
    from .port_release_response import PortReleaseResponse
    from .port_statistics import PortStatistics
    from .port_use_response import PortUseResponse
    from .ports_released_response import PortsReleasedResponse
    from .proposal_out import ProposalOut
    from .proposal_out_state import ProposalOutState
    from .provider_info_out import ProviderInfoOut
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
_dynamic_imports: typing.Dict[str, str] = {
    "AllocationConfig": ".allocation_config",
    "BudgetConfig": ".budget_config",
    "BudgetScope": ".budget_scope",
    "ClusterOut": ".cluster_out",
    "ClusterState": ".cluster_state",
    "CreateClusterResponse": ".create_cluster_response",
    "CreateNodeResponse": ".create_node_response",
    "DeleteClusterResponse": ".delete_cluster_response",
    "DeleteNodeResponse": ".delete_node_response",
    "GetClusterResponse": ".get_cluster_response",
    "GetNodeResponse": ".get_node_response",
    "GetProposalsResponse": ".get_proposals_response",
    "HttpGenericError": ".http_generic_error",
    "HttpValidationError": ".http_validation_error",
    "ImportableElement": ".importable_element",
    "ImportableElementOneValue": ".importable_element_one_value",
    "MarketConfig": ".market_config",
    "MarketConfigDemand": ".market_config_demand",
    "NetworkConfig": ".network_config",
    "NodeConfig": ".node_config",
    "NodeNetworkConfig": ".node_network_config",
    "NodeOut": ".node_out",
    "NodeState": ".node_state",
    "PaymentConfig": ".payment_config",
    "PortAllocationResponse": ".port_allocation_response",
    "PortConfigResponse": ".port_config_response",
    "PortReleaseResponse": ".port_release_response",
    "PortStatistics": ".port_statistics",
    "PortUseResponse": ".port_use_response",
    "PortsReleasedResponse": ".ports_released_response",
    "ProposalOut": ".proposal_out",
    "ProposalOutState": ".proposal_out_state",
    "ProviderInfoOut": ".provider_info_out",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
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
    "BudgetConfig",
    "BudgetScope",
    "ClusterOut",
    "ClusterState",
    "CreateClusterResponse",
    "CreateNodeResponse",
    "DeleteClusterResponse",
    "DeleteNodeResponse",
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
    "ValidationError",
    "ValidationErrorLocItem",
]
