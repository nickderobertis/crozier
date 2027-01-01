



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .action import Action
    from .bundle import Bundle
    from .bundle_list_response import BundleListResponse
    from .bundle_output import BundleOutput
    from .bundle_schema_version import BundleSchemaVersion
    from .claim import Claim
    from .claim_list_response import ClaimListResponse
    from .claim_result import ClaimResult
    from .claim_result_list_response import ClaimResultListResponse
    from .claim_result_output import ClaimResultOutput
    from .claim_result_status import ClaimResultStatus
    from .credential import Credential
    from .definition import Definition
    from .dependencies import Dependencies
    from .dependency import Dependency
    from .dependency_version import DependencyVersion
    from .error import Error
    from .image import Image
    from .invocation_image import InvocationImage
    from .maintainer import Maintainer
    from .parameter import Parameter
    from .parameter_destination import ParameterDestination
    from .parameter_source import ParameterSource
    from .parameter_source_output import ParameterSourceOutput
    from .parameter_source_priority_item import ParameterSourcePriorityItem
    from .parameter_source_sources import ParameterSourceSources
    from .parameter_sources import ParameterSources
    from .relocation_mapping import RelocationMapping
    from .simple_type import SimpleType
    from .status import Status
    from .status_component import StatusComponent
    from .status_list_response import StatusListResponse
_dynamic_imports: typing.Dict[str, str] = {
    "Action": ".action",
    "Bundle": ".bundle",
    "BundleListResponse": ".bundle_list_response",
    "BundleOutput": ".bundle_output",
    "BundleSchemaVersion": ".bundle_schema_version",
    "Claim": ".claim",
    "ClaimListResponse": ".claim_list_response",
    "ClaimResult": ".claim_result",
    "ClaimResultListResponse": ".claim_result_list_response",
    "ClaimResultOutput": ".claim_result_output",
    "ClaimResultStatus": ".claim_result_status",
    "Credential": ".credential",
    "Definition": ".definition",
    "Dependencies": ".dependencies",
    "Dependency": ".dependency",
    "DependencyVersion": ".dependency_version",
    "Error": ".error",
    "Image": ".image",
    "InvocationImage": ".invocation_image",
    "Maintainer": ".maintainer",
    "Parameter": ".parameter",
    "ParameterDestination": ".parameter_destination",
    "ParameterSource": ".parameter_source",
    "ParameterSourceOutput": ".parameter_source_output",
    "ParameterSourcePriorityItem": ".parameter_source_priority_item",
    "ParameterSourceSources": ".parameter_source_sources",
    "ParameterSources": ".parameter_sources",
    "RelocationMapping": ".relocation_mapping",
    "SimpleType": ".simple_type",
    "Status": ".status",
    "StatusComponent": ".status_component",
    "StatusListResponse": ".status_list_response",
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
    "Credential",
    "Definition",
    "Dependencies",
    "Dependency",
    "DependencyVersion",
    "Error",
    "Image",
    "InvocationImage",
    "Maintainer",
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
]
