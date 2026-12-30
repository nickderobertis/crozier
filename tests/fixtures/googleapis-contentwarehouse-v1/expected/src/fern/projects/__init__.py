



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestAlt,
        ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestXgafv,
        ContentwarehouseProjectsLocationsDocumentSchemasListRequestAlt,
        ContentwarehouseProjectsLocationsDocumentSchemasListRequestXgafv,
        ContentwarehouseProjectsLocationsDocumentsCreateRequestAlt,
        ContentwarehouseProjectsLocationsDocumentsCreateRequestXgafv,
        ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestAlt,
        ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestXgafv,
        ContentwarehouseProjectsLocationsDocumentsFetchAclRequestAlt,
        ContentwarehouseProjectsLocationsDocumentsFetchAclRequestXgafv,
        ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestAlt,
        ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestXgafv,
        ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestAlt,
        ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestXgafv,
        ContentwarehouseProjectsLocationsDocumentsLockRequestAlt,
        ContentwarehouseProjectsLocationsDocumentsLockRequestXgafv,
        ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestAlt,
        ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestXgafv,
        ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestAlt,
        ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestXgafv,
        ContentwarehouseProjectsLocationsDocumentsSearchRequestAlt,
        ContentwarehouseProjectsLocationsDocumentsSearchRequestXgafv,
        ContentwarehouseProjectsLocationsDocumentsSetAclRequestAlt,
        ContentwarehouseProjectsLocationsDocumentsSetAclRequestXgafv,
        ContentwarehouseProjectsLocationsGetStatusRequestAlt,
        ContentwarehouseProjectsLocationsGetStatusRequestXgafv,
        ContentwarehouseProjectsLocationsInitializeRequestAlt,
        ContentwarehouseProjectsLocationsInitializeRequestXgafv,
        ContentwarehouseProjectsLocationsRuleSetsCreateRequestAlt,
        ContentwarehouseProjectsLocationsRuleSetsCreateRequestXgafv,
        ContentwarehouseProjectsLocationsRuleSetsListRequestAlt,
        ContentwarehouseProjectsLocationsRuleSetsListRequestXgafv,
        ContentwarehouseProjectsLocationsRunPipelineRequestAlt,
        ContentwarehouseProjectsLocationsRunPipelineRequestXgafv,
        ContentwarehouseProjectsLocationsSynonymSetsCreateRequestAlt,
        ContentwarehouseProjectsLocationsSynonymSetsCreateRequestXgafv,
        ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestAlt,
        ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestXgafv,
        ContentwarehouseProjectsLocationsSynonymSetsGetRequestAlt,
        ContentwarehouseProjectsLocationsSynonymSetsGetRequestXgafv,
        ContentwarehouseProjectsLocationsSynonymSetsListRequestAlt,
        ContentwarehouseProjectsLocationsSynonymSetsListRequestXgafv,
        ContentwarehouseProjectsLocationsSynonymSetsPatchRequestAlt,
        ContentwarehouseProjectsLocationsSynonymSetsPatchRequestXgafv,
        GoogleCloudContentwarehouseV1InitializeProjectRequestAccessControlMode,
        GoogleCloudContentwarehouseV1InitializeProjectRequestDatabaseType,
        GoogleCloudContentwarehouseV1InitializeProjectRequestDocumentCreatorDefaultRole,
        GoogleCloudContentwarehouseV1SearchDocumentsRequestTotalResultSize,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsDocumentSchemasListRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsDocumentSchemasListRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsDocumentsCreateRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsDocumentsCreateRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsDocumentsFetchAclRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsDocumentsFetchAclRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsDocumentsLockRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsDocumentsLockRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsDocumentsSearchRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsDocumentsSearchRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsDocumentsSetAclRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsDocumentsSetAclRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsGetStatusRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsGetStatusRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsInitializeRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsInitializeRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsRuleSetsCreateRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsRuleSetsCreateRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsRuleSetsListRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsRuleSetsListRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsRunPipelineRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsRunPipelineRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsSynonymSetsCreateRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsSynonymSetsCreateRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsSynonymSetsGetRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsSynonymSetsGetRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsSynonymSetsListRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsSynonymSetsListRequestXgafv": ".types",
    "ContentwarehouseProjectsLocationsSynonymSetsPatchRequestAlt": ".types",
    "ContentwarehouseProjectsLocationsSynonymSetsPatchRequestXgafv": ".types",
    "GoogleCloudContentwarehouseV1InitializeProjectRequestAccessControlMode": ".types",
    "GoogleCloudContentwarehouseV1InitializeProjectRequestDatabaseType": ".types",
    "GoogleCloudContentwarehouseV1InitializeProjectRequestDocumentCreatorDefaultRole": ".types",
    "GoogleCloudContentwarehouseV1SearchDocumentsRequestTotalResultSize": ".types",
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
    "ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestAlt",
    "ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestXgafv",
    "ContentwarehouseProjectsLocationsDocumentSchemasListRequestAlt",
    "ContentwarehouseProjectsLocationsDocumentSchemasListRequestXgafv",
    "ContentwarehouseProjectsLocationsDocumentsCreateRequestAlt",
    "ContentwarehouseProjectsLocationsDocumentsCreateRequestXgafv",
    "ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestAlt",
    "ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestXgafv",
    "ContentwarehouseProjectsLocationsDocumentsFetchAclRequestAlt",
    "ContentwarehouseProjectsLocationsDocumentsFetchAclRequestXgafv",
    "ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestAlt",
    "ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestXgafv",
    "ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestAlt",
    "ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestXgafv",
    "ContentwarehouseProjectsLocationsDocumentsLockRequestAlt",
    "ContentwarehouseProjectsLocationsDocumentsLockRequestXgafv",
    "ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestAlt",
    "ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestXgafv",
    "ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestAlt",
    "ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestXgafv",
    "ContentwarehouseProjectsLocationsDocumentsSearchRequestAlt",
    "ContentwarehouseProjectsLocationsDocumentsSearchRequestXgafv",
    "ContentwarehouseProjectsLocationsDocumentsSetAclRequestAlt",
    "ContentwarehouseProjectsLocationsDocumentsSetAclRequestXgafv",
    "ContentwarehouseProjectsLocationsGetStatusRequestAlt",
    "ContentwarehouseProjectsLocationsGetStatusRequestXgafv",
    "ContentwarehouseProjectsLocationsInitializeRequestAlt",
    "ContentwarehouseProjectsLocationsInitializeRequestXgafv",
    "ContentwarehouseProjectsLocationsRuleSetsCreateRequestAlt",
    "ContentwarehouseProjectsLocationsRuleSetsCreateRequestXgafv",
    "ContentwarehouseProjectsLocationsRuleSetsListRequestAlt",
    "ContentwarehouseProjectsLocationsRuleSetsListRequestXgafv",
    "ContentwarehouseProjectsLocationsRunPipelineRequestAlt",
    "ContentwarehouseProjectsLocationsRunPipelineRequestXgafv",
    "ContentwarehouseProjectsLocationsSynonymSetsCreateRequestAlt",
    "ContentwarehouseProjectsLocationsSynonymSetsCreateRequestXgafv",
    "ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestAlt",
    "ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestXgafv",
    "ContentwarehouseProjectsLocationsSynonymSetsGetRequestAlt",
    "ContentwarehouseProjectsLocationsSynonymSetsGetRequestXgafv",
    "ContentwarehouseProjectsLocationsSynonymSetsListRequestAlt",
    "ContentwarehouseProjectsLocationsSynonymSetsListRequestXgafv",
    "ContentwarehouseProjectsLocationsSynonymSetsPatchRequestAlt",
    "ContentwarehouseProjectsLocationsSynonymSetsPatchRequestXgafv",
    "GoogleCloudContentwarehouseV1InitializeProjectRequestAccessControlMode",
    "GoogleCloudContentwarehouseV1InitializeProjectRequestDatabaseType",
    "GoogleCloudContentwarehouseV1InitializeProjectRequestDocumentCreatorDefaultRole",
    "GoogleCloudContentwarehouseV1SearchDocumentsRequestTotalResultSize",
]
