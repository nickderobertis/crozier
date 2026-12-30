



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .delete_open_forms_form_integrations_integrationid_response import (
        DeleteOpenFormsFormIntegrationsIntegrationidResponse,
    )
    from .post_open_forms_form_integrations_request_data import PostOpenFormsFormIntegrationsRequestData
    from .post_open_forms_form_integrations_request_integration_id import (
        PostOpenFormsFormIntegrationsRequestIntegrationId,
    )
    from .post_open_forms_form_integrations_request_status import PostOpenFormsFormIntegrationsRequestStatus
    from .post_open_forms_form_integrations_response import PostOpenFormsFormIntegrationsResponse
    from .put_open_forms_form_integrations_integrationid_request_data import (
        PutOpenFormsFormIntegrationsIntegrationidRequestData,
    )
    from .put_open_forms_form_integrations_integrationid_request_integration_id import (
        PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId,
    )
    from .put_open_forms_form_integrations_integrationid_request_status import (
        PutOpenFormsFormIntegrationsIntegrationidRequestStatus,
    )
    from .put_open_forms_form_integrations_integrationid_response import (
        PutOpenFormsFormIntegrationsIntegrationidResponse,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "DeleteOpenFormsFormIntegrationsIntegrationidResponse": ".delete_open_forms_form_integrations_integrationid_response",
    "PostOpenFormsFormIntegrationsRequestData": ".post_open_forms_form_integrations_request_data",
    "PostOpenFormsFormIntegrationsRequestIntegrationId": ".post_open_forms_form_integrations_request_integration_id",
    "PostOpenFormsFormIntegrationsRequestStatus": ".post_open_forms_form_integrations_request_status",
    "PostOpenFormsFormIntegrationsResponse": ".post_open_forms_form_integrations_response",
    "PutOpenFormsFormIntegrationsIntegrationidRequestData": ".put_open_forms_form_integrations_integrationid_request_data",
    "PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId": ".put_open_forms_form_integrations_integrationid_request_integration_id",
    "PutOpenFormsFormIntegrationsIntegrationidRequestStatus": ".put_open_forms_form_integrations_integrationid_request_status",
    "PutOpenFormsFormIntegrationsIntegrationidResponse": ".put_open_forms_form_integrations_integrationid_response",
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
    "DeleteOpenFormsFormIntegrationsIntegrationidResponse",
    "PostOpenFormsFormIntegrationsRequestData",
    "PostOpenFormsFormIntegrationsRequestIntegrationId",
    "PostOpenFormsFormIntegrationsRequestStatus",
    "PostOpenFormsFormIntegrationsResponse",
    "PutOpenFormsFormIntegrationsIntegrationidRequestData",
    "PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId",
    "PutOpenFormsFormIntegrationsIntegrationidRequestStatus",
    "PutOpenFormsFormIntegrationsIntegrationidResponse",
]
