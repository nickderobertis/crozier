



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AcceptableUsageDto,
        AclDto,
        BadRequestErrorBody,
        ContactDto,
        DataspaceDto,
        ForbiddenErrorBody,
        InternalServerErrorBody,
        LegaltagsDto,
        NotAcceptableErrorBody,
        NotFoundErrorBody,
        TechnicalAssuranceDto,
        TooManyRequestsErrorBody,
        UnauthorizedErrorBody,
    )
    from .errors import (
        BadRequestError,
        ForbiddenError,
        InternalServerError,
        NotAcceptableError,
        NotFoundError,
        TooManyRequestsError,
        UnauthorizedError,
    )
    from .resources import (
        DataArrayReadApiGetArrayMetaDataResponse,
        DataArrayReadApiGetArrayMetaDataResponseArrayType,
        DataArrayReadApiGetArrayMetaDataResponseUid,
        DataArrayReadApiGetArrayRequestFormat,
        DataArrayReadApiGetArrayResponse,
        DataArrayReadApiGetArrayResponseData,
        DataArrayReadApiGetArrayResponseUid,
        DataArrayReadApiGetObjectArraysResponseItem,
        DataArrayReadApiGetObjectArraysResponseItemArrayType,
        DataArrayReadApiGetObjectArraysResponseItemUid,
        ObjectsReadApiGetDataObjectRequestFormat,
        ObjectsReadApiGetDataObjectResponseItem,
        ObjectsReadApiGetDataObjectResponseItemCitation,
        ResourcesReadApiGraphResourcesResponseItem,
        ResourcesReadApiGraphResourcesResponseItemActiveStatus,
        ResourcesReadApiGraphSourcesResponseItem,
        ResourcesReadApiGraphSourcesResponseItemActiveStatus,
        ResourcesReadApiGraphTargetsResponseItem,
        ResourcesReadApiGraphTargetsResponseItemActiveStatus,
        ResourcesReadApiListDataspacesResponseItem,
        ResourcesReadApiListResourcesByTypesResponseItem,
        ResourcesReadApiListResourcesByTypesResponseItemActiveStatus,
        ResourcesReadApiListResourcesResponseItem,
        ResourcesReadApiListResourcesResponseItemActiveStatus,
        ResourcesReadApiListSourcesResponseItem,
        ResourcesReadApiListSourcesResponseItemActiveStatus,
        ResourcesReadApiListTargetsResponseItem,
        ResourcesReadApiListTargetsResponseItemActiveStatus,
        ResourcesReadApiListTypesResponseItem,
    )
    from . import health, manifest, resources
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .health import HealthApiInfoResponse
    from .manifest import ObjectsManifestApiGetManifestResponseItem
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AcceptableUsageDto": ".types",
    "AclDto": ".types",
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "BadRequestErrorBody": ".types",
    "ContactDto": ".types",
    "DataArrayReadApiGetArrayMetaDataResponse": ".resources",
    "DataArrayReadApiGetArrayMetaDataResponseArrayType": ".resources",
    "DataArrayReadApiGetArrayMetaDataResponseUid": ".resources",
    "DataArrayReadApiGetArrayRequestFormat": ".resources",
    "DataArrayReadApiGetArrayResponse": ".resources",
    "DataArrayReadApiGetArrayResponseData": ".resources",
    "DataArrayReadApiGetArrayResponseUid": ".resources",
    "DataArrayReadApiGetObjectArraysResponseItem": ".resources",
    "DataArrayReadApiGetObjectArraysResponseItemArrayType": ".resources",
    "DataArrayReadApiGetObjectArraysResponseItemUid": ".resources",
    "DataspaceDto": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "ForbiddenErrorBody": ".types",
    "HealthApiInfoResponse": ".health",
    "InternalServerError": ".errors",
    "InternalServerErrorBody": ".types",
    "LegaltagsDto": ".types",
    "NotAcceptableError": ".errors",
    "NotAcceptableErrorBody": ".types",
    "NotFoundError": ".errors",
    "NotFoundErrorBody": ".types",
    "ObjectsManifestApiGetManifestResponseItem": ".manifest",
    "ObjectsReadApiGetDataObjectRequestFormat": ".resources",
    "ObjectsReadApiGetDataObjectResponseItem": ".resources",
    "ObjectsReadApiGetDataObjectResponseItemCitation": ".resources",
    "ResourcesReadApiGraphResourcesResponseItem": ".resources",
    "ResourcesReadApiGraphResourcesResponseItemActiveStatus": ".resources",
    "ResourcesReadApiGraphSourcesResponseItem": ".resources",
    "ResourcesReadApiGraphSourcesResponseItemActiveStatus": ".resources",
    "ResourcesReadApiGraphTargetsResponseItem": ".resources",
    "ResourcesReadApiGraphTargetsResponseItemActiveStatus": ".resources",
    "ResourcesReadApiListDataspacesResponseItem": ".resources",
    "ResourcesReadApiListResourcesByTypesResponseItem": ".resources",
    "ResourcesReadApiListResourcesByTypesResponseItemActiveStatus": ".resources",
    "ResourcesReadApiListResourcesResponseItem": ".resources",
    "ResourcesReadApiListResourcesResponseItemActiveStatus": ".resources",
    "ResourcesReadApiListSourcesResponseItem": ".resources",
    "ResourcesReadApiListSourcesResponseItemActiveStatus": ".resources",
    "ResourcesReadApiListTargetsResponseItem": ".resources",
    "ResourcesReadApiListTargetsResponseItemActiveStatus": ".resources",
    "ResourcesReadApiListTypesResponseItem": ".resources",
    "TechnicalAssuranceDto": ".types",
    "TooManyRequestsError": ".errors",
    "TooManyRequestsErrorBody": ".types",
    "UnauthorizedError": ".errors",
    "UnauthorizedErrorBody": ".types",
    "__version__": ".version",
    "health": ".health",
    "manifest": ".manifest",
    "resources": ".resources",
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
    "AcceptableUsageDto",
    "AclDto",
    "AsyncFernApi",
    "BadRequestError",
    "BadRequestErrorBody",
    "ContactDto",
    "DataArrayReadApiGetArrayMetaDataResponse",
    "DataArrayReadApiGetArrayMetaDataResponseArrayType",
    "DataArrayReadApiGetArrayMetaDataResponseUid",
    "DataArrayReadApiGetArrayRequestFormat",
    "DataArrayReadApiGetArrayResponse",
    "DataArrayReadApiGetArrayResponseData",
    "DataArrayReadApiGetArrayResponseUid",
    "DataArrayReadApiGetObjectArraysResponseItem",
    "DataArrayReadApiGetObjectArraysResponseItemArrayType",
    "DataArrayReadApiGetObjectArraysResponseItemUid",
    "DataspaceDto",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "ForbiddenErrorBody",
    "HealthApiInfoResponse",
    "InternalServerError",
    "InternalServerErrorBody",
    "LegaltagsDto",
    "NotAcceptableError",
    "NotAcceptableErrorBody",
    "NotFoundError",
    "NotFoundErrorBody",
    "ObjectsManifestApiGetManifestResponseItem",
    "ObjectsReadApiGetDataObjectRequestFormat",
    "ObjectsReadApiGetDataObjectResponseItem",
    "ObjectsReadApiGetDataObjectResponseItemCitation",
    "ResourcesReadApiGraphResourcesResponseItem",
    "ResourcesReadApiGraphResourcesResponseItemActiveStatus",
    "ResourcesReadApiGraphSourcesResponseItem",
    "ResourcesReadApiGraphSourcesResponseItemActiveStatus",
    "ResourcesReadApiGraphTargetsResponseItem",
    "ResourcesReadApiGraphTargetsResponseItemActiveStatus",
    "ResourcesReadApiListDataspacesResponseItem",
    "ResourcesReadApiListResourcesByTypesResponseItem",
    "ResourcesReadApiListResourcesByTypesResponseItemActiveStatus",
    "ResourcesReadApiListResourcesResponseItem",
    "ResourcesReadApiListResourcesResponseItemActiveStatus",
    "ResourcesReadApiListSourcesResponseItem",
    "ResourcesReadApiListSourcesResponseItemActiveStatus",
    "ResourcesReadApiListTargetsResponseItem",
    "ResourcesReadApiListTargetsResponseItemActiveStatus",
    "ResourcesReadApiListTypesResponseItem",
    "TechnicalAssuranceDto",
    "TooManyRequestsError",
    "TooManyRequestsErrorBody",
    "UnauthorizedError",
    "UnauthorizedErrorBody",
    "__version__",
    "health",
    "manifest",
    "resources",
]
