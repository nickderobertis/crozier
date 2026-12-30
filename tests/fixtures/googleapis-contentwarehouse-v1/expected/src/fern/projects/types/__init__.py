



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .contentwarehouse_projects_locations_document_schemas_create_request_alt import (
        ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestAlt,
    )
    from .contentwarehouse_projects_locations_document_schemas_create_request_xgafv import (
        ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestXgafv,
    )
    from .contentwarehouse_projects_locations_document_schemas_list_request_alt import (
        ContentwarehouseProjectsLocationsDocumentSchemasListRequestAlt,
    )
    from .contentwarehouse_projects_locations_document_schemas_list_request_xgafv import (
        ContentwarehouseProjectsLocationsDocumentSchemasListRequestXgafv,
    )
    from .contentwarehouse_projects_locations_documents_create_request_alt import (
        ContentwarehouseProjectsLocationsDocumentsCreateRequestAlt,
    )
    from .contentwarehouse_projects_locations_documents_create_request_xgafv import (
        ContentwarehouseProjectsLocationsDocumentsCreateRequestXgafv,
    )
    from .contentwarehouse_projects_locations_documents_document_links_create_request_alt import (
        ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestAlt,
    )
    from .contentwarehouse_projects_locations_documents_document_links_create_request_xgafv import (
        ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestXgafv,
    )
    from .contentwarehouse_projects_locations_documents_fetch_acl_request_alt import (
        ContentwarehouseProjectsLocationsDocumentsFetchAclRequestAlt,
    )
    from .contentwarehouse_projects_locations_documents_fetch_acl_request_xgafv import (
        ContentwarehouseProjectsLocationsDocumentsFetchAclRequestXgafv,
    )
    from .contentwarehouse_projects_locations_documents_linked_sources_request_alt import (
        ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestAlt,
    )
    from .contentwarehouse_projects_locations_documents_linked_sources_request_xgafv import (
        ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestXgafv,
    )
    from .contentwarehouse_projects_locations_documents_linked_targets_request_alt import (
        ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestAlt,
    )
    from .contentwarehouse_projects_locations_documents_linked_targets_request_xgafv import (
        ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestXgafv,
    )
    from .contentwarehouse_projects_locations_documents_lock_request_alt import (
        ContentwarehouseProjectsLocationsDocumentsLockRequestAlt,
    )
    from .contentwarehouse_projects_locations_documents_lock_request_xgafv import (
        ContentwarehouseProjectsLocationsDocumentsLockRequestXgafv,
    )
    from .contentwarehouse_projects_locations_documents_reference_id_delete_request_alt import (
        ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestAlt,
    )
    from .contentwarehouse_projects_locations_documents_reference_id_delete_request_xgafv import (
        ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestXgafv,
    )
    from .contentwarehouse_projects_locations_documents_reference_id_get_request_alt import (
        ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestAlt,
    )
    from .contentwarehouse_projects_locations_documents_reference_id_get_request_xgafv import (
        ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestXgafv,
    )
    from .contentwarehouse_projects_locations_documents_search_request_alt import (
        ContentwarehouseProjectsLocationsDocumentsSearchRequestAlt,
    )
    from .contentwarehouse_projects_locations_documents_search_request_xgafv import (
        ContentwarehouseProjectsLocationsDocumentsSearchRequestXgafv,
    )
    from .contentwarehouse_projects_locations_documents_set_acl_request_alt import (
        ContentwarehouseProjectsLocationsDocumentsSetAclRequestAlt,
    )
    from .contentwarehouse_projects_locations_documents_set_acl_request_xgafv import (
        ContentwarehouseProjectsLocationsDocumentsSetAclRequestXgafv,
    )
    from .contentwarehouse_projects_locations_get_status_request_alt import (
        ContentwarehouseProjectsLocationsGetStatusRequestAlt,
    )
    from .contentwarehouse_projects_locations_get_status_request_xgafv import (
        ContentwarehouseProjectsLocationsGetStatusRequestXgafv,
    )
    from .contentwarehouse_projects_locations_initialize_request_alt import (
        ContentwarehouseProjectsLocationsInitializeRequestAlt,
    )
    from .contentwarehouse_projects_locations_initialize_request_xgafv import (
        ContentwarehouseProjectsLocationsInitializeRequestXgafv,
    )
    from .contentwarehouse_projects_locations_rule_sets_create_request_alt import (
        ContentwarehouseProjectsLocationsRuleSetsCreateRequestAlt,
    )
    from .contentwarehouse_projects_locations_rule_sets_create_request_xgafv import (
        ContentwarehouseProjectsLocationsRuleSetsCreateRequestXgafv,
    )
    from .contentwarehouse_projects_locations_rule_sets_list_request_alt import (
        ContentwarehouseProjectsLocationsRuleSetsListRequestAlt,
    )
    from .contentwarehouse_projects_locations_rule_sets_list_request_xgafv import (
        ContentwarehouseProjectsLocationsRuleSetsListRequestXgafv,
    )
    from .contentwarehouse_projects_locations_run_pipeline_request_alt import (
        ContentwarehouseProjectsLocationsRunPipelineRequestAlt,
    )
    from .contentwarehouse_projects_locations_run_pipeline_request_xgafv import (
        ContentwarehouseProjectsLocationsRunPipelineRequestXgafv,
    )
    from .contentwarehouse_projects_locations_synonym_sets_create_request_alt import (
        ContentwarehouseProjectsLocationsSynonymSetsCreateRequestAlt,
    )
    from .contentwarehouse_projects_locations_synonym_sets_create_request_xgafv import (
        ContentwarehouseProjectsLocationsSynonymSetsCreateRequestXgafv,
    )
    from .contentwarehouse_projects_locations_synonym_sets_delete_request_alt import (
        ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestAlt,
    )
    from .contentwarehouse_projects_locations_synonym_sets_delete_request_xgafv import (
        ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestXgafv,
    )
    from .contentwarehouse_projects_locations_synonym_sets_get_request_alt import (
        ContentwarehouseProjectsLocationsSynonymSetsGetRequestAlt,
    )
    from .contentwarehouse_projects_locations_synonym_sets_get_request_xgafv import (
        ContentwarehouseProjectsLocationsSynonymSetsGetRequestXgafv,
    )
    from .contentwarehouse_projects_locations_synonym_sets_list_request_alt import (
        ContentwarehouseProjectsLocationsSynonymSetsListRequestAlt,
    )
    from .contentwarehouse_projects_locations_synonym_sets_list_request_xgafv import (
        ContentwarehouseProjectsLocationsSynonymSetsListRequestXgafv,
    )
    from .contentwarehouse_projects_locations_synonym_sets_patch_request_alt import (
        ContentwarehouseProjectsLocationsSynonymSetsPatchRequestAlt,
    )
    from .contentwarehouse_projects_locations_synonym_sets_patch_request_xgafv import (
        ContentwarehouseProjectsLocationsSynonymSetsPatchRequestXgafv,
    )
    from .google_cloud_contentwarehouse_v1initialize_project_request_access_control_mode import (
        GoogleCloudContentwarehouseV1InitializeProjectRequestAccessControlMode,
    )
    from .google_cloud_contentwarehouse_v1initialize_project_request_database_type import (
        GoogleCloudContentwarehouseV1InitializeProjectRequestDatabaseType,
    )
    from .google_cloud_contentwarehouse_v1initialize_project_request_document_creator_default_role import (
        GoogleCloudContentwarehouseV1InitializeProjectRequestDocumentCreatorDefaultRole,
    )
    from .google_cloud_contentwarehouse_v1search_documents_request_total_result_size import (
        GoogleCloudContentwarehouseV1SearchDocumentsRequestTotalResultSize,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestAlt": ".contentwarehouse_projects_locations_document_schemas_create_request_alt",
    "ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestXgafv": ".contentwarehouse_projects_locations_document_schemas_create_request_xgafv",
    "ContentwarehouseProjectsLocationsDocumentSchemasListRequestAlt": ".contentwarehouse_projects_locations_document_schemas_list_request_alt",
    "ContentwarehouseProjectsLocationsDocumentSchemasListRequestXgafv": ".contentwarehouse_projects_locations_document_schemas_list_request_xgafv",
    "ContentwarehouseProjectsLocationsDocumentsCreateRequestAlt": ".contentwarehouse_projects_locations_documents_create_request_alt",
    "ContentwarehouseProjectsLocationsDocumentsCreateRequestXgafv": ".contentwarehouse_projects_locations_documents_create_request_xgafv",
    "ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestAlt": ".contentwarehouse_projects_locations_documents_document_links_create_request_alt",
    "ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestXgafv": ".contentwarehouse_projects_locations_documents_document_links_create_request_xgafv",
    "ContentwarehouseProjectsLocationsDocumentsFetchAclRequestAlt": ".contentwarehouse_projects_locations_documents_fetch_acl_request_alt",
    "ContentwarehouseProjectsLocationsDocumentsFetchAclRequestXgafv": ".contentwarehouse_projects_locations_documents_fetch_acl_request_xgafv",
    "ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestAlt": ".contentwarehouse_projects_locations_documents_linked_sources_request_alt",
    "ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestXgafv": ".contentwarehouse_projects_locations_documents_linked_sources_request_xgafv",
    "ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestAlt": ".contentwarehouse_projects_locations_documents_linked_targets_request_alt",
    "ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestXgafv": ".contentwarehouse_projects_locations_documents_linked_targets_request_xgafv",
    "ContentwarehouseProjectsLocationsDocumentsLockRequestAlt": ".contentwarehouse_projects_locations_documents_lock_request_alt",
    "ContentwarehouseProjectsLocationsDocumentsLockRequestXgafv": ".contentwarehouse_projects_locations_documents_lock_request_xgafv",
    "ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestAlt": ".contentwarehouse_projects_locations_documents_reference_id_delete_request_alt",
    "ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestXgafv": ".contentwarehouse_projects_locations_documents_reference_id_delete_request_xgafv",
    "ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestAlt": ".contentwarehouse_projects_locations_documents_reference_id_get_request_alt",
    "ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestXgafv": ".contentwarehouse_projects_locations_documents_reference_id_get_request_xgafv",
    "ContentwarehouseProjectsLocationsDocumentsSearchRequestAlt": ".contentwarehouse_projects_locations_documents_search_request_alt",
    "ContentwarehouseProjectsLocationsDocumentsSearchRequestXgafv": ".contentwarehouse_projects_locations_documents_search_request_xgafv",
    "ContentwarehouseProjectsLocationsDocumentsSetAclRequestAlt": ".contentwarehouse_projects_locations_documents_set_acl_request_alt",
    "ContentwarehouseProjectsLocationsDocumentsSetAclRequestXgafv": ".contentwarehouse_projects_locations_documents_set_acl_request_xgafv",
    "ContentwarehouseProjectsLocationsGetStatusRequestAlt": ".contentwarehouse_projects_locations_get_status_request_alt",
    "ContentwarehouseProjectsLocationsGetStatusRequestXgafv": ".contentwarehouse_projects_locations_get_status_request_xgafv",
    "ContentwarehouseProjectsLocationsInitializeRequestAlt": ".contentwarehouse_projects_locations_initialize_request_alt",
    "ContentwarehouseProjectsLocationsInitializeRequestXgafv": ".contentwarehouse_projects_locations_initialize_request_xgafv",
    "ContentwarehouseProjectsLocationsRuleSetsCreateRequestAlt": ".contentwarehouse_projects_locations_rule_sets_create_request_alt",
    "ContentwarehouseProjectsLocationsRuleSetsCreateRequestXgafv": ".contentwarehouse_projects_locations_rule_sets_create_request_xgafv",
    "ContentwarehouseProjectsLocationsRuleSetsListRequestAlt": ".contentwarehouse_projects_locations_rule_sets_list_request_alt",
    "ContentwarehouseProjectsLocationsRuleSetsListRequestXgafv": ".contentwarehouse_projects_locations_rule_sets_list_request_xgafv",
    "ContentwarehouseProjectsLocationsRunPipelineRequestAlt": ".contentwarehouse_projects_locations_run_pipeline_request_alt",
    "ContentwarehouseProjectsLocationsRunPipelineRequestXgafv": ".contentwarehouse_projects_locations_run_pipeline_request_xgafv",
    "ContentwarehouseProjectsLocationsSynonymSetsCreateRequestAlt": ".contentwarehouse_projects_locations_synonym_sets_create_request_alt",
    "ContentwarehouseProjectsLocationsSynonymSetsCreateRequestXgafv": ".contentwarehouse_projects_locations_synonym_sets_create_request_xgafv",
    "ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestAlt": ".contentwarehouse_projects_locations_synonym_sets_delete_request_alt",
    "ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestXgafv": ".contentwarehouse_projects_locations_synonym_sets_delete_request_xgafv",
    "ContentwarehouseProjectsLocationsSynonymSetsGetRequestAlt": ".contentwarehouse_projects_locations_synonym_sets_get_request_alt",
    "ContentwarehouseProjectsLocationsSynonymSetsGetRequestXgafv": ".contentwarehouse_projects_locations_synonym_sets_get_request_xgafv",
    "ContentwarehouseProjectsLocationsSynonymSetsListRequestAlt": ".contentwarehouse_projects_locations_synonym_sets_list_request_alt",
    "ContentwarehouseProjectsLocationsSynonymSetsListRequestXgafv": ".contentwarehouse_projects_locations_synonym_sets_list_request_xgafv",
    "ContentwarehouseProjectsLocationsSynonymSetsPatchRequestAlt": ".contentwarehouse_projects_locations_synonym_sets_patch_request_alt",
    "ContentwarehouseProjectsLocationsSynonymSetsPatchRequestXgafv": ".contentwarehouse_projects_locations_synonym_sets_patch_request_xgafv",
    "GoogleCloudContentwarehouseV1InitializeProjectRequestAccessControlMode": ".google_cloud_contentwarehouse_v1initialize_project_request_access_control_mode",
    "GoogleCloudContentwarehouseV1InitializeProjectRequestDatabaseType": ".google_cloud_contentwarehouse_v1initialize_project_request_database_type",
    "GoogleCloudContentwarehouseV1InitializeProjectRequestDocumentCreatorDefaultRole": ".google_cloud_contentwarehouse_v1initialize_project_request_document_creator_default_role",
    "GoogleCloudContentwarehouseV1SearchDocumentsRequestTotalResultSize": ".google_cloud_contentwarehouse_v1search_documents_request_total_result_size",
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
