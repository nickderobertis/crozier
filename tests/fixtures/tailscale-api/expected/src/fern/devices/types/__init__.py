



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .batch_update_custom_device_posture_attributes_request_nodes_value_value import (
        BatchUpdateCustomDevicePostureAttributesRequestNodesValueValue,
    )
    from .batch_update_custom_device_posture_attributes_request_nodes_value_value_value import (
        BatchUpdateCustomDevicePostureAttributesRequestNodesValueValueValue,
    )
    from .get_device_request_fields import GetDeviceRequestFields
    from .list_tailnet_devices_request_fields import ListTailnetDevicesRequestFields
    from .list_tailnet_devices_response import ListTailnetDevicesResponse
    from .set_custom_device_posture_attributes_request_value import SetCustomDevicePostureAttributesRequestValue
_dynamic_imports: typing.Dict[str, str] = {
    "BatchUpdateCustomDevicePostureAttributesRequestNodesValueValue": ".batch_update_custom_device_posture_attributes_request_nodes_value_value",
    "BatchUpdateCustomDevicePostureAttributesRequestNodesValueValueValue": ".batch_update_custom_device_posture_attributes_request_nodes_value_value_value",
    "GetDeviceRequestFields": ".get_device_request_fields",
    "ListTailnetDevicesRequestFields": ".list_tailnet_devices_request_fields",
    "ListTailnetDevicesResponse": ".list_tailnet_devices_response",
    "SetCustomDevicePostureAttributesRequestValue": ".set_custom_device_posture_attributes_request_value",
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
    "BatchUpdateCustomDevicePostureAttributesRequestNodesValueValue",
    "BatchUpdateCustomDevicePostureAttributesRequestNodesValueValueValue",
    "GetDeviceRequestFields",
    "ListTailnetDevicesRequestFields",
    "ListTailnetDevicesResponse",
    "SetCustomDevicePostureAttributesRequestValue",
]
