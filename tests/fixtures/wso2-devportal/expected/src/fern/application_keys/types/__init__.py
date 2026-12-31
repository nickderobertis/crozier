



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .application_key_generate_request_additional_properties import (
        ApplicationKeyGenerateRequestAdditionalProperties,
    )
    from .application_key_generate_request_key_type import ApplicationKeyGenerateRequestKeyType
    from .application_key_mapping_request_key_type import ApplicationKeyMappingRequestKeyType
    from .get_applications_application_id_keys_key_type_request_key_type import (
        GetApplicationsApplicationIdKeysKeyTypeRequestKeyType,
    )
    from .post_applications_application_id_keys_key_type_clean_up_request_key_type import (
        PostApplicationsApplicationIdKeysKeyTypeCleanUpRequestKeyType,
    )
    from .post_applications_application_id_keys_key_type_regenerate_secret_request_key_type import (
        PostApplicationsApplicationIdKeysKeyTypeRegenerateSecretRequestKeyType,
    )
    from .put_applications_application_id_keys_key_type_request_key_type import (
        PutApplicationsApplicationIdKeysKeyTypeRequestKeyType,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "ApplicationKeyGenerateRequestAdditionalProperties": ".application_key_generate_request_additional_properties",
    "ApplicationKeyGenerateRequestKeyType": ".application_key_generate_request_key_type",
    "ApplicationKeyMappingRequestKeyType": ".application_key_mapping_request_key_type",
    "GetApplicationsApplicationIdKeysKeyTypeRequestKeyType": ".get_applications_application_id_keys_key_type_request_key_type",
    "PostApplicationsApplicationIdKeysKeyTypeCleanUpRequestKeyType": ".post_applications_application_id_keys_key_type_clean_up_request_key_type",
    "PostApplicationsApplicationIdKeysKeyTypeRegenerateSecretRequestKeyType": ".post_applications_application_id_keys_key_type_regenerate_secret_request_key_type",
    "PutApplicationsApplicationIdKeysKeyTypeRequestKeyType": ".put_applications_application_id_keys_key_type_request_key_type",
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
    "ApplicationKeyGenerateRequestAdditionalProperties",
    "ApplicationKeyGenerateRequestKeyType",
    "ApplicationKeyMappingRequestKeyType",
    "GetApplicationsApplicationIdKeysKeyTypeRequestKeyType",
    "PostApplicationsApplicationIdKeysKeyTypeCleanUpRequestKeyType",
    "PostApplicationsApplicationIdKeysKeyTypeRegenerateSecretRequestKeyType",
    "PutApplicationsApplicationIdKeysKeyTypeRequestKeyType",
]
