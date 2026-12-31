



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_microservice_response import CreateMicroserviceResponse
    from .create_microservice_volume_mapping_response import CreateMicroserviceVolumeMappingResponse
    from .create_microservice_yaml_response import CreateMicroserviceYamlResponse
    from .create_system_microservice_volume_mapping_response import CreateSystemMicroserviceVolumeMappingResponse
    from .get_system_microservices_list_response import GetSystemMicroservicesListResponse
    from .get_system_microservices_list_response_microservices_item import (
        GetSystemMicroservicesListResponseMicroservicesItem,
    )
    from .new_microservice_request_application import NewMicroserviceRequestApplication
    from .new_microservice_request_images_item import NewMicroserviceRequestImagesItem
    from .new_microservice_request_service_account import NewMicroserviceRequestServiceAccount
_dynamic_imports: typing.Dict[str, str] = {
    "CreateMicroserviceResponse": ".create_microservice_response",
    "CreateMicroserviceVolumeMappingResponse": ".create_microservice_volume_mapping_response",
    "CreateMicroserviceYamlResponse": ".create_microservice_yaml_response",
    "CreateSystemMicroserviceVolumeMappingResponse": ".create_system_microservice_volume_mapping_response",
    "GetSystemMicroservicesListResponse": ".get_system_microservices_list_response",
    "GetSystemMicroservicesListResponseMicroservicesItem": ".get_system_microservices_list_response_microservices_item",
    "NewMicroserviceRequestApplication": ".new_microservice_request_application",
    "NewMicroserviceRequestImagesItem": ".new_microservice_request_images_item",
    "NewMicroserviceRequestServiceAccount": ".new_microservice_request_service_account",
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
    "CreateMicroserviceResponse",
    "CreateMicroserviceVolumeMappingResponse",
    "CreateMicroserviceYamlResponse",
    "CreateSystemMicroserviceVolumeMappingResponse",
    "GetSystemMicroservicesListResponse",
    "GetSystemMicroservicesListResponseMicroservicesItem",
    "NewMicroserviceRequestApplication",
    "NewMicroserviceRequestImagesItem",
    "NewMicroserviceRequestServiceAccount",
]
