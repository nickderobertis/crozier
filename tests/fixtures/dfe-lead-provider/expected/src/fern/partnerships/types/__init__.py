



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .partnership_create_request_data import PartnershipCreateRequestData
    from .partnership_create_request_data_attributes import PartnershipCreateRequestDataAttributes
    from .partnership_create_request_data_type import PartnershipCreateRequestDataType
    from .partnership_update_request_data import PartnershipUpdateRequestData
    from .partnership_update_request_data_attributes import PartnershipUpdateRequestDataAttributes
    from .partnership_update_request_data_type import PartnershipUpdateRequestDataType
_dynamic_imports: typing.Dict[str, str] = {
    "PartnershipCreateRequestData": ".partnership_create_request_data",
    "PartnershipCreateRequestDataAttributes": ".partnership_create_request_data_attributes",
    "PartnershipCreateRequestDataType": ".partnership_create_request_data_type",
    "PartnershipUpdateRequestData": ".partnership_update_request_data",
    "PartnershipUpdateRequestDataAttributes": ".partnership_update_request_data_attributes",
    "PartnershipUpdateRequestDataType": ".partnership_update_request_data_type",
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
    "PartnershipCreateRequestData",
    "PartnershipCreateRequestDataAttributes",
    "PartnershipCreateRequestDataType",
    "PartnershipUpdateRequestData",
    "PartnershipUpdateRequestDataAttributes",
    "PartnershipUpdateRequestDataType",
]
