

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.google_cloud_contentwarehouse_v1cloud_ai_document_option import (
    GoogleCloudContentwarehouseV1CloudAiDocumentOption,
)
from ..types.google_cloud_contentwarehouse_v1create_document_response import (
    GoogleCloudContentwarehouseV1CreateDocumentResponse,
)
from ..types.google_cloud_contentwarehouse_v1document import GoogleCloudContentwarehouseV1Document
from ..types.google_cloud_contentwarehouse_v1document_link import GoogleCloudContentwarehouseV1DocumentLink
from ..types.google_cloud_contentwarehouse_v1document_query import GoogleCloudContentwarehouseV1DocumentQuery
from ..types.google_cloud_contentwarehouse_v1document_schema import GoogleCloudContentwarehouseV1DocumentSchema
from ..types.google_cloud_contentwarehouse_v1export_to_cdw_pipeline import (
    GoogleCloudContentwarehouseV1ExportToCdwPipeline,
)
from ..types.google_cloud_contentwarehouse_v1fetch_acl_response import GoogleCloudContentwarehouseV1FetchAclResponse
from ..types.google_cloud_contentwarehouse_v1gcs_ingest_pipeline import GoogleCloudContentwarehouseV1GcsIngestPipeline
from ..types.google_cloud_contentwarehouse_v1gcs_ingest_with_doc_ai_processors_pipeline import (
    GoogleCloudContentwarehouseV1GcsIngestWithDocAiProcessorsPipeline,
)
from ..types.google_cloud_contentwarehouse_v1histogram_query import GoogleCloudContentwarehouseV1HistogramQuery
from ..types.google_cloud_contentwarehouse_v1list_document_schemas_response import (
    GoogleCloudContentwarehouseV1ListDocumentSchemasResponse,
)
from ..types.google_cloud_contentwarehouse_v1list_linked_sources_response import (
    GoogleCloudContentwarehouseV1ListLinkedSourcesResponse,
)
from ..types.google_cloud_contentwarehouse_v1list_linked_targets_response import (
    GoogleCloudContentwarehouseV1ListLinkedTargetsResponse,
)
from ..types.google_cloud_contentwarehouse_v1list_rule_sets_response import (
    GoogleCloudContentwarehouseV1ListRuleSetsResponse,
)
from ..types.google_cloud_contentwarehouse_v1list_synonym_sets_response import (
    GoogleCloudContentwarehouseV1ListSynonymSetsResponse,
)
from ..types.google_cloud_contentwarehouse_v1process_with_doc_ai_pipeline import (
    GoogleCloudContentwarehouseV1ProcessWithDocAiPipeline,
)
from ..types.google_cloud_contentwarehouse_v1project_status import GoogleCloudContentwarehouseV1ProjectStatus
from ..types.google_cloud_contentwarehouse_v1property_definition import GoogleCloudContentwarehouseV1PropertyDefinition
from ..types.google_cloud_contentwarehouse_v1request_metadata import GoogleCloudContentwarehouseV1RequestMetadata
from ..types.google_cloud_contentwarehouse_v1rule import GoogleCloudContentwarehouseV1Rule
from ..types.google_cloud_contentwarehouse_v1rule_set import GoogleCloudContentwarehouseV1RuleSet
from ..types.google_cloud_contentwarehouse_v1search_documents_response import (
    GoogleCloudContentwarehouseV1SearchDocumentsResponse,
)
from ..types.google_cloud_contentwarehouse_v1set_acl_response import GoogleCloudContentwarehouseV1SetAclResponse
from ..types.google_cloud_contentwarehouse_v1synonym_set import GoogleCloudContentwarehouseV1SynonymSet
from ..types.google_cloud_contentwarehouse_v1synonym_set_synonym import GoogleCloudContentwarehouseV1SynonymSetSynonym
from ..types.google_cloud_contentwarehouse_v1user_info import GoogleCloudContentwarehouseV1UserInfo
from ..types.google_iam_v1policy import GoogleIamV1Policy
from ..types.google_longrunning_operation import GoogleLongrunningOperation
from ..types.google_protobuf_empty import GoogleProtobufEmpty
from .types.contentwarehouse_projects_locations_document_schemas_create_request_alt import (
    ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestAlt,
)
from .types.contentwarehouse_projects_locations_document_schemas_create_request_xgafv import (
    ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestXgafv,
)
from .types.contentwarehouse_projects_locations_document_schemas_list_request_alt import (
    ContentwarehouseProjectsLocationsDocumentSchemasListRequestAlt,
)
from .types.contentwarehouse_projects_locations_document_schemas_list_request_xgafv import (
    ContentwarehouseProjectsLocationsDocumentSchemasListRequestXgafv,
)
from .types.contentwarehouse_projects_locations_documents_create_request_alt import (
    ContentwarehouseProjectsLocationsDocumentsCreateRequestAlt,
)
from .types.contentwarehouse_projects_locations_documents_create_request_xgafv import (
    ContentwarehouseProjectsLocationsDocumentsCreateRequestXgafv,
)
from .types.contentwarehouse_projects_locations_documents_document_links_create_request_alt import (
    ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestAlt,
)
from .types.contentwarehouse_projects_locations_documents_document_links_create_request_xgafv import (
    ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestXgafv,
)
from .types.contentwarehouse_projects_locations_documents_fetch_acl_request_alt import (
    ContentwarehouseProjectsLocationsDocumentsFetchAclRequestAlt,
)
from .types.contentwarehouse_projects_locations_documents_fetch_acl_request_xgafv import (
    ContentwarehouseProjectsLocationsDocumentsFetchAclRequestXgafv,
)
from .types.contentwarehouse_projects_locations_documents_linked_sources_request_alt import (
    ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestAlt,
)
from .types.contentwarehouse_projects_locations_documents_linked_sources_request_xgafv import (
    ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestXgafv,
)
from .types.contentwarehouse_projects_locations_documents_linked_targets_request_alt import (
    ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestAlt,
)
from .types.contentwarehouse_projects_locations_documents_linked_targets_request_xgafv import (
    ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestXgafv,
)
from .types.contentwarehouse_projects_locations_documents_lock_request_alt import (
    ContentwarehouseProjectsLocationsDocumentsLockRequestAlt,
)
from .types.contentwarehouse_projects_locations_documents_lock_request_xgafv import (
    ContentwarehouseProjectsLocationsDocumentsLockRequestXgafv,
)
from .types.contentwarehouse_projects_locations_documents_reference_id_delete_request_alt import (
    ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestAlt,
)
from .types.contentwarehouse_projects_locations_documents_reference_id_delete_request_xgafv import (
    ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestXgafv,
)
from .types.contentwarehouse_projects_locations_documents_reference_id_get_request_alt import (
    ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestAlt,
)
from .types.contentwarehouse_projects_locations_documents_reference_id_get_request_xgafv import (
    ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestXgafv,
)
from .types.contentwarehouse_projects_locations_documents_search_request_alt import (
    ContentwarehouseProjectsLocationsDocumentsSearchRequestAlt,
)
from .types.contentwarehouse_projects_locations_documents_search_request_xgafv import (
    ContentwarehouseProjectsLocationsDocumentsSearchRequestXgafv,
)
from .types.contentwarehouse_projects_locations_documents_set_acl_request_alt import (
    ContentwarehouseProjectsLocationsDocumentsSetAclRequestAlt,
)
from .types.contentwarehouse_projects_locations_documents_set_acl_request_xgafv import (
    ContentwarehouseProjectsLocationsDocumentsSetAclRequestXgafv,
)
from .types.contentwarehouse_projects_locations_get_status_request_alt import (
    ContentwarehouseProjectsLocationsGetStatusRequestAlt,
)
from .types.contentwarehouse_projects_locations_get_status_request_xgafv import (
    ContentwarehouseProjectsLocationsGetStatusRequestXgafv,
)
from .types.contentwarehouse_projects_locations_initialize_request_alt import (
    ContentwarehouseProjectsLocationsInitializeRequestAlt,
)
from .types.contentwarehouse_projects_locations_initialize_request_xgafv import (
    ContentwarehouseProjectsLocationsInitializeRequestXgafv,
)
from .types.contentwarehouse_projects_locations_rule_sets_create_request_alt import (
    ContentwarehouseProjectsLocationsRuleSetsCreateRequestAlt,
)
from .types.contentwarehouse_projects_locations_rule_sets_create_request_xgafv import (
    ContentwarehouseProjectsLocationsRuleSetsCreateRequestXgafv,
)
from .types.contentwarehouse_projects_locations_rule_sets_list_request_alt import (
    ContentwarehouseProjectsLocationsRuleSetsListRequestAlt,
)
from .types.contentwarehouse_projects_locations_rule_sets_list_request_xgafv import (
    ContentwarehouseProjectsLocationsRuleSetsListRequestXgafv,
)
from .types.contentwarehouse_projects_locations_run_pipeline_request_alt import (
    ContentwarehouseProjectsLocationsRunPipelineRequestAlt,
)
from .types.contentwarehouse_projects_locations_run_pipeline_request_xgafv import (
    ContentwarehouseProjectsLocationsRunPipelineRequestXgafv,
)
from .types.contentwarehouse_projects_locations_synonym_sets_create_request_alt import (
    ContentwarehouseProjectsLocationsSynonymSetsCreateRequestAlt,
)
from .types.contentwarehouse_projects_locations_synonym_sets_create_request_xgafv import (
    ContentwarehouseProjectsLocationsSynonymSetsCreateRequestXgafv,
)
from .types.contentwarehouse_projects_locations_synonym_sets_delete_request_alt import (
    ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestAlt,
)
from .types.contentwarehouse_projects_locations_synonym_sets_delete_request_xgafv import (
    ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestXgafv,
)
from .types.contentwarehouse_projects_locations_synonym_sets_get_request_alt import (
    ContentwarehouseProjectsLocationsSynonymSetsGetRequestAlt,
)
from .types.contentwarehouse_projects_locations_synonym_sets_get_request_xgafv import (
    ContentwarehouseProjectsLocationsSynonymSetsGetRequestXgafv,
)
from .types.contentwarehouse_projects_locations_synonym_sets_list_request_alt import (
    ContentwarehouseProjectsLocationsSynonymSetsListRequestAlt,
)
from .types.contentwarehouse_projects_locations_synonym_sets_list_request_xgafv import (
    ContentwarehouseProjectsLocationsSynonymSetsListRequestXgafv,
)
from .types.contentwarehouse_projects_locations_synonym_sets_patch_request_alt import (
    ContentwarehouseProjectsLocationsSynonymSetsPatchRequestAlt,
)
from .types.contentwarehouse_projects_locations_synonym_sets_patch_request_xgafv import (
    ContentwarehouseProjectsLocationsSynonymSetsPatchRequestXgafv,
)
from .types.google_cloud_contentwarehouse_v1initialize_project_request_access_control_mode import (
    GoogleCloudContentwarehouseV1InitializeProjectRequestAccessControlMode,
)
from .types.google_cloud_contentwarehouse_v1initialize_project_request_database_type import (
    GoogleCloudContentwarehouseV1InitializeProjectRequestDatabaseType,
)
from .types.google_cloud_contentwarehouse_v1initialize_project_request_document_creator_default_role import (
    GoogleCloudContentwarehouseV1InitializeProjectRequestDocumentCreatorDefaultRole,
)
from .types.google_cloud_contentwarehouse_v1search_documents_request_total_result_size import (
    GoogleCloudContentwarehouseV1SearchDocumentsRequestTotalResultSize,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawProjectsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def contentwarehouse_projects_locations_get_status(
        self,
        location: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsGetStatusRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsGetStatusRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudContentwarehouseV1ProjectStatus]:
        """
        Get the project status.

        Parameters
        ----------
        location : str
            Required. The location to be queried Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsGetStatusRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsGetStatusRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudContentwarehouseV1ProjectStatus]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(location)}:getStatus",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1ProjectStatus,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1ProjectStatus,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_initialize(
        self,
        location: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsInitializeRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsInitializeRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        access_control_mode: typing.Optional[
            GoogleCloudContentwarehouseV1InitializeProjectRequestAccessControlMode
        ] = OMIT,
        database_type: typing.Optional[GoogleCloudContentwarehouseV1InitializeProjectRequestDatabaseType] = OMIT,
        document_creator_default_role: typing.Optional[
            GoogleCloudContentwarehouseV1InitializeProjectRequestDocumentCreatorDefaultRole
        ] = OMIT,
        enable_cal_user_email_logging: typing.Optional[bool] = OMIT,
        kms_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleLongrunningOperation]:
        """
        Provisions resources for given tenant project. Returns a long running operation.

        Parameters
        ----------
        location : str
            Required. The location to be initialized Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsInitializeRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsInitializeRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        access_control_mode : typing.Optional[GoogleCloudContentwarehouseV1InitializeProjectRequestAccessControlMode]
            Required. The access control mode for accessing the customer data

        database_type : typing.Optional[GoogleCloudContentwarehouseV1InitializeProjectRequestDatabaseType]
            Required. The type of database used to store customer data

        document_creator_default_role : typing.Optional[GoogleCloudContentwarehouseV1InitializeProjectRequestDocumentCreatorDefaultRole]
            Optional. The default role for the person who create a document.

        enable_cal_user_email_logging : typing.Optional[bool]
            Optional. Whether to enable CAL user email logging.

        kms_key : typing.Optional[str]
            Optional. The KMS key used for CMEK encryption. It is required that the kms key is in the same region as the endpoint. The same key will be used for all provisioned resources, if encryption is available. If the kms_key is left empty, no encryption will be enforced.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleLongrunningOperation]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(location)}:initialize",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "accessControlMode": access_control_mode,
                "databaseType": database_type,
                "documentCreatorDefaultRole": document_creator_default_role,
                "enableCalUserEmailLogging": enable_cal_user_email_logging,
                "kmsKey": kms_key,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleLongrunningOperation,
                    parse_obj_as(
                        type_=GoogleLongrunningOperation,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_synonym_sets_get(
        self,
        name: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsGetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsGetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudContentwarehouseV1SynonymSet]:
        """
        Gets a SynonymSet for a particular context. Throws a NOT_FOUND exception if the Synonymset does not exist

        Parameters
        ----------
        name : str
            Required. The name of the synonymSet to retrieve Format: projects/{project_number}/locations/{location}/synonymSets/{context}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsGetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsGetRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudContentwarehouseV1SynonymSet]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1SynonymSet,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1SynonymSet,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_synonym_sets_delete(
        self,
        name: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleProtobufEmpty]:
        """
        Deletes a SynonymSet for a given context. Throws a NOT_FOUND exception if the SynonymSet is not found.

        Parameters
        ----------
        name : str
            Required. The name of the synonymSet to delete Format: projects/{project_number}/locations/{location}/synonymSets/{context}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleProtobufEmpty]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}",
            method="DELETE",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleProtobufEmpty,
                    parse_obj_as(
                        type_=GoogleProtobufEmpty,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_synonym_sets_patch(
        self,
        name_: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsPatchRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsPatchRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        context: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        synonyms: typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1SynonymSetSynonym]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudContentwarehouseV1SynonymSet]:
        """
        Remove the existing SynonymSet for the context and replaces it with a new one. Throws a NOT_FOUND exception if the SynonymSet is not found.

        Parameters
        ----------
        name_ : str
            Required. The name of the synonymSet to update Format: projects/{project_number}/locations/{location}/synonymSets/{context}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsPatchRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsPatchRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        context : typing.Optional[str]
            This is a freeform field. Example contexts can be "sales," "engineering," "real estate," "accounting," etc. The context can be supplied during search requests.

        name : typing.Optional[str]
            The resource name of the SynonymSet This is mandatory for google.api.resource. Format: projects/{project_number}/locations/{location}/synonymSets/{context}.

        synonyms : typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1SynonymSetSynonym]]
            List of Synonyms for the context.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudContentwarehouseV1SynonymSet]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name_)}",
            method="PATCH",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "context": context,
                "name": name,
                "synonyms": convert_and_respect_annotation_metadata(
                    object_=synonyms,
                    annotation=typing.Sequence[GoogleCloudContentwarehouseV1SynonymSetSynonym],
                    direction="write",
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1SynonymSet,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1SynonymSet,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_documents_reference_id_delete(
        self,
        name: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleProtobufEmpty]:
        """
        Deletes a document. Returns NOT_FOUND if the document does not exist.

        Parameters
        ----------
        name : str
            Required. The name of the document to delete. Format: projects/{project_number}/locations/{location}/documents/{document_id} or projects/{project_number}/locations/{location}/documents/referenceId/{reference_id}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the end user, used to enforce access control for the service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleProtobufEmpty]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:delete",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleProtobufEmpty,
                    parse_obj_as(
                        type_=GoogleProtobufEmpty,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_documents_reference_id_get(
        self,
        name: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudContentwarehouseV1Document]:
        """
        Gets a document. Returns NOT_FOUND if the document does not exist.

        Parameters
        ----------
        name : str
            Required. The name of the document to retrieve. Format: projects/{project_number}/locations/{location}/documents/{document_id} or projects/{project_number}/locations/{location}/documents/referenceId/{reference_id}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the end user, used to enforce access control for the service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudContentwarehouseV1Document]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:get",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1Document,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1Document,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_documents_lock(
        self,
        name: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsLockRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsLockRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        collection_id: typing.Optional[str] = OMIT,
        locking_user: typing.Optional[GoogleCloudContentwarehouseV1UserInfo] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudContentwarehouseV1Document]:
        """
        Lock the document so the document cannot be updated by other users.

        Parameters
        ----------
        name : str
            Required. The name of the document to lock. Format: projects/{project_number}/locations/{location}/documents/{document}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsLockRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsLockRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        collection_id : typing.Optional[str]
            The collection the document connects to.

        locking_user : typing.Optional[GoogleCloudContentwarehouseV1UserInfo]
            The user information who locks the document.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudContentwarehouseV1Document]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:lock",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "collectionId": collection_id,
                "lockingUser": convert_and_respect_annotation_metadata(
                    object_=locking_user, annotation=GoogleCloudContentwarehouseV1UserInfo, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1Document,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1Document,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_run_pipeline(
        self,
        name: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsRunPipelineRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsRunPipelineRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        export_cdw_pipeline: typing.Optional[GoogleCloudContentwarehouseV1ExportToCdwPipeline] = OMIT,
        gcs_ingest_pipeline: typing.Optional[GoogleCloudContentwarehouseV1GcsIngestPipeline] = OMIT,
        gcs_ingest_with_doc_ai_processors_pipeline: typing.Optional[
            GoogleCloudContentwarehouseV1GcsIngestWithDocAiProcessorsPipeline
        ] = OMIT,
        process_with_doc_ai_pipeline: typing.Optional[GoogleCloudContentwarehouseV1ProcessWithDocAiPipeline] = OMIT,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleLongrunningOperation]:
        """
        Run a predefined pipeline.

        Parameters
        ----------
        name : str
            Required. The resource name which owns the resources of the pipeline. Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsRunPipelineRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsRunPipelineRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        export_cdw_pipeline : typing.Optional[GoogleCloudContentwarehouseV1ExportToCdwPipeline]
            Export docuemnts from Document Warehouse to CDW for training purpose.

        gcs_ingest_pipeline : typing.Optional[GoogleCloudContentwarehouseV1GcsIngestPipeline]
            Cloud Storage ingestion pipeline.

        gcs_ingest_with_doc_ai_processors_pipeline : typing.Optional[GoogleCloudContentwarehouseV1GcsIngestWithDocAiProcessorsPipeline]
            Use DocAI processors to process documents in Cloud Storage and ingest them to Document Warehouse.

        process_with_doc_ai_pipeline : typing.Optional[GoogleCloudContentwarehouseV1ProcessWithDocAiPipeline]
            Use a DocAI processor to process documents in Document Warehouse, and re-ingest the updated results into Document Warehouse.

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the end user, used to enforce access control for the service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleLongrunningOperation]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:runPipeline",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "exportCdwPipeline": convert_and_respect_annotation_metadata(
                    object_=export_cdw_pipeline,
                    annotation=GoogleCloudContentwarehouseV1ExportToCdwPipeline,
                    direction="write",
                ),
                "gcsIngestPipeline": convert_and_respect_annotation_metadata(
                    object_=gcs_ingest_pipeline,
                    annotation=GoogleCloudContentwarehouseV1GcsIngestPipeline,
                    direction="write",
                ),
                "gcsIngestWithDocAiProcessorsPipeline": convert_and_respect_annotation_metadata(
                    object_=gcs_ingest_with_doc_ai_processors_pipeline,
                    annotation=GoogleCloudContentwarehouseV1GcsIngestWithDocAiProcessorsPipeline,
                    direction="write",
                ),
                "processWithDocAiPipeline": convert_and_respect_annotation_metadata(
                    object_=process_with_doc_ai_pipeline,
                    annotation=GoogleCloudContentwarehouseV1ProcessWithDocAiPipeline,
                    direction="write",
                ),
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleLongrunningOperation,
                    parse_obj_as(
                        type_=GoogleLongrunningOperation,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_documents_document_links_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        document_link: typing.Optional[GoogleCloudContentwarehouseV1DocumentLink] = OMIT,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudContentwarehouseV1DocumentLink]:
        """
        Create a link between a source document and a target document.

        Parameters
        ----------
        parent : str
            Required. Parent of the document-link to be created. parent of document-link should be a document. Format: projects/{project_number}/locations/{location}/documents/{source_document_id}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        document_link : typing.Optional[GoogleCloudContentwarehouseV1DocumentLink]
            Required. Document links associated with the source documents (source_document_id).

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the document creator, used to enforce access control for the service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudContentwarehouseV1DocumentLink]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/documentLinks",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "documentLink": convert_and_respect_annotation_metadata(
                    object_=document_link, annotation=GoogleCloudContentwarehouseV1DocumentLink, direction="write"
                ),
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1DocumentLink,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1DocumentLink,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_document_schemas_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudContentwarehouseV1ListDocumentSchemasResponse]:
        """
        Lists document schemas.

        Parameters
        ----------
        parent : str
            Required. The parent, which owns this collection of document schemas. Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        page_size : typing.Optional[int]
            The maximum number of document schemas to return. The service may return fewer than this value. If unspecified, at most 50 document schemas will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000.

        page_token : typing.Optional[str]
            A page token, received from a previous `ListDocumentSchemas` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListDocumentSchemas` must match the call that provided the page token.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudContentwarehouseV1ListDocumentSchemasResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/documentSchemas",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "pageSize": page_size,
                "pageToken": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1ListDocumentSchemasResponse,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1ListDocumentSchemasResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_document_schemas_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        create_time: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        document_is_folder: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        property_definitions: typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1PropertyDefinition]] = OMIT,
        update_time: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudContentwarehouseV1DocumentSchema]:
        """
        Creates a document schema.

        Parameters
        ----------
        parent : str
            Required. The parent name.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        create_time : typing.Optional[str]
            Output only. The time when the document schema is created.

        description : typing.Optional[str]
            Schema description.

        display_name : typing.Optional[str]
            Required. Name of the schema given by the user. Must be unique per project.

        document_is_folder : typing.Optional[bool]
            Document Type, true refers the document is a folder, otherwise it is a typical document.

        name : typing.Optional[str]
            The resource name of the document schema. Format: projects/{project_number}/locations/{location}/documentSchemas/{document_schema_id}. The name is ignored when creating a document schema.

        property_definitions : typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1PropertyDefinition]]
            Document details.

        update_time : typing.Optional[str]
            Output only. The time when the document schema is last updated.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudContentwarehouseV1DocumentSchema]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/documentSchemas",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "createTime": create_time,
                "description": description,
                "displayName": display_name,
                "documentIsFolder": document_is_folder,
                "name": name,
                "propertyDefinitions": convert_and_respect_annotation_metadata(
                    object_=property_definitions,
                    annotation=typing.Sequence[GoogleCloudContentwarehouseV1PropertyDefinition],
                    direction="write",
                ),
                "updateTime": update_time,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1DocumentSchema,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1DocumentSchema,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_documents_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        cloud_ai_document_option: typing.Optional[GoogleCloudContentwarehouseV1CloudAiDocumentOption] = OMIT,
        create_mask: typing.Optional[str] = OMIT,
        document: typing.Optional[GoogleCloudContentwarehouseV1Document] = OMIT,
        policy: typing.Optional[GoogleIamV1Policy] = OMIT,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudContentwarehouseV1CreateDocumentResponse]:
        """
        Creates a document.

        Parameters
        ----------
        parent : str
            Required. The parent name. Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        cloud_ai_document_option : typing.Optional[GoogleCloudContentwarehouseV1CloudAiDocumentOption]
            Request Option for processing Cloud AI Document in Document Warehouse. This field offers limited support for mapping entities from Cloud AI Document to Warehouse Document. Please consult with product team before using this field and other available options.

        create_mask : typing.Optional[str]
            Field mask for creating Document fields. If mask path is empty, it means all fields are masked. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask.

        document : typing.Optional[GoogleCloudContentwarehouseV1Document]
            Required. The document to create.

        policy : typing.Optional[GoogleIamV1Policy]
            Default document policy during creation. This refers to an Identity and Access (IAM) policy, which specifies access controls for the Document. Conditions defined in the policy will be ignored.

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the end user, used to enforce access control for the service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudContentwarehouseV1CreateDocumentResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/documents",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "cloudAiDocumentOption": convert_and_respect_annotation_metadata(
                    object_=cloud_ai_document_option,
                    annotation=GoogleCloudContentwarehouseV1CloudAiDocumentOption,
                    direction="write",
                ),
                "createMask": create_mask,
                "document": convert_and_respect_annotation_metadata(
                    object_=document, annotation=GoogleCloudContentwarehouseV1Document, direction="write"
                ),
                "policy": convert_and_respect_annotation_metadata(
                    object_=policy, annotation=GoogleIamV1Policy, direction="write"
                ),
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1CreateDocumentResponse,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1CreateDocumentResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_documents_search(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsSearchRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsSearchRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        document_query: typing.Optional[GoogleCloudContentwarehouseV1DocumentQuery] = OMIT,
        histogram_queries: typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1HistogramQuery]] = OMIT,
        offset: typing.Optional[int] = OMIT,
        order_by: typing.Optional[str] = OMIT,
        page_size: typing.Optional[int] = OMIT,
        page_token: typing.Optional[str] = OMIT,
        qa_size_limit: typing.Optional[int] = OMIT,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        require_total_size: typing.Optional[bool] = OMIT,
        total_result_size: typing.Optional[GoogleCloudContentwarehouseV1SearchDocumentsRequestTotalResultSize] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudContentwarehouseV1SearchDocumentsResponse]:
        """
        Searches for documents using provided SearchDocumentsRequest. This call only returns documents that the caller has permission to search against.

        Parameters
        ----------
        parent : str
            Required. The parent, which owns this collection of documents. Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsSearchRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsSearchRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        document_query : typing.Optional[GoogleCloudContentwarehouseV1DocumentQuery]
            Query used to search against documents (keyword, filters, etc.).

        histogram_queries : typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1HistogramQuery]]
            An expression specifying a histogram request against matching documents. Expression syntax is an aggregation function call with histogram facets and other options. The following aggregation functions are supported: * `count(string_histogram_facet)`: Count the number of matching entities for each distinct attribute value. Data types: * Histogram facet (aka filterable properties): Facet names with format <schema id>.<facet>. Facets will have the format of: `a-zA-Z`. If the facet is a child facet, then the parent hierarchy needs to be specified separated by dots in the prefix after the schema id. Thus, the format for a multi- level facet is: <schema id>.<parent facet name>. <child facet name>. Example: schema123.root_parent_facet.middle_facet.child_facet * DocumentSchemaId: (with no schema id prefix) to get histograms for each document type (returns the schema id path, e.g. projects/12345/locations/us-west/documentSchemas/abc123). Example expression: * Document type counts: count('DocumentSchemaId') * For schema id, abc123, get the counts for MORTGAGE_TYPE: count('abc123.MORTGAGE_TYPE')

        offset : typing.Optional[int]
            An integer that specifies the current offset (that is, starting result location, amongst the documents deemed by the API as relevant) in search results. This field is only considered if page_token is unset. The maximum allowed value is 5000. Otherwise an error is thrown. For example, 0 means to return results starting from the first matching document, and 10 means to return from the 11th document. This can be used for pagination, (for example, pageSize = 10 and offset = 10 means to return from the second page).

        order_by : typing.Optional[str]
            The criteria determining how search results are sorted. For non-empty query, default is `"relevance desc"`. For empty query, default is `"upload_date desc"`. Supported options are: * `"relevance desc"`: By relevance descending, as determined by the API algorithms. * `"upload_date desc"`: By upload date descending. * `"upload_date"`: By upload date ascending. * `"update_date desc"`: By last updated date descending. * `"update_date"`: By last updated date ascending. * `"retrieval_importance desc"`: By retrieval importance of properties descending. This feature is still under development, please do not use unless otherwise instructed to do so.

        page_size : typing.Optional[int]
            A limit on the number of documents returned in the search results. Increasing this value above the default value of 10 can increase search response time. The value can be between 1 and 100.

        page_token : typing.Optional[str]
            The token specifying the current offset within search results. See SearchDocumentsResponse.next_page_token for an explanation of how to obtain the next set of query results.

        qa_size_limit : typing.Optional[int]
            Experimental, do not use. The limit on the number of documents returned for the question-answering feature. To enable the question-answering feature, set [DocumentQuery].is_nl_query to true.

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the end user, used to enforce access control and improve the search quality of the service.

        require_total_size : typing.Optional[bool]
            Controls if the search document request requires the return of a total size of matched documents. See SearchDocumentsResponse.total_size. Enabling this flag may adversely impact performance. Hint: If this is used with pagination, set this flag on the initial query but set this to false on subsequent page calls (keep the total count locally). Defaults to false.

        total_result_size : typing.Optional[GoogleCloudContentwarehouseV1SearchDocumentsRequestTotalResultSize]
            Controls if the search document request requires the return of a total size of matched documents. See SearchDocumentsResponse.total_size.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudContentwarehouseV1SearchDocumentsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/documents:search",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "documentQuery": convert_and_respect_annotation_metadata(
                    object_=document_query, annotation=GoogleCloudContentwarehouseV1DocumentQuery, direction="write"
                ),
                "histogramQueries": convert_and_respect_annotation_metadata(
                    object_=histogram_queries,
                    annotation=typing.Sequence[GoogleCloudContentwarehouseV1HistogramQuery],
                    direction="write",
                ),
                "offset": offset,
                "orderBy": order_by,
                "pageSize": page_size,
                "pageToken": page_token,
                "qaSizeLimit": qa_size_limit,
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
                "requireTotalSize": require_total_size,
                "totalResultSize": total_result_size,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1SearchDocumentsResponse,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1SearchDocumentsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_documents_linked_sources(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        page_size: typing.Optional[int] = OMIT,
        page_token: typing.Optional[str] = OMIT,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudContentwarehouseV1ListLinkedSourcesResponse]:
        """
        Return all source document-links from the document.

        Parameters
        ----------
        parent : str
            Required. The name of the document, for which all source links are returned. Format: projects/{project_number}/locations/{location}/documents/{source_document_id}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        page_size : typing.Optional[int]
            The maximum number of document-links to return. The service may return fewer than this value. If unspecified, at most 50 document-links will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000.

        page_token : typing.Optional[str]
            A page token, received from a previous `ListLinkedSources` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListLinkedSources` must match the call that provided the page token.

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the document creator, used to enforce access control for the service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudContentwarehouseV1ListLinkedSourcesResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/linkedSources",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "pageSize": page_size,
                "pageToken": page_token,
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1ListLinkedSourcesResponse,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1ListLinkedSourcesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_documents_linked_targets(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudContentwarehouseV1ListLinkedTargetsResponse]:
        """
        Return all target document-links from the document.

        Parameters
        ----------
        parent : str
            Required. The name of the document, for which all target links are returned. Format: projects/{project_number}/locations/{location}/documents/{target_document_id}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the document creator, used to enforce access control for the service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudContentwarehouseV1ListLinkedTargetsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/linkedTargets",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1ListLinkedTargetsResponse,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1ListLinkedTargetsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_rule_sets_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsRuleSetsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsRuleSetsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudContentwarehouseV1ListRuleSetsResponse]:
        """
        Lists rulesets.

        Parameters
        ----------
        parent : str
            Required. The parent, which owns this collection of document. Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsRuleSetsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsRuleSetsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        page_size : typing.Optional[int]
            The maximum number of rule sets to return. The service may return fewer than this value. If unspecified, at most 50 rule sets will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000.

        page_token : typing.Optional[str]
            A page token, received from a previous `ListRuleSets` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListRuleSets` must match the call that provided the page token.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudContentwarehouseV1ListRuleSetsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/ruleSets",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "pageSize": page_size,
                "pageToken": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1ListRuleSetsResponse,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1ListRuleSetsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_rule_sets_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsRuleSetsCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsRuleSetsCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        description: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        rules: typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1Rule]] = OMIT,
        source: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudContentwarehouseV1RuleSet]:
        """
        Creates a ruleset.

        Parameters
        ----------
        parent : str
            Required. The parent name. Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsRuleSetsCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsRuleSetsCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        description : typing.Optional[str]
            Short description of the rule-set.

        name : typing.Optional[str]
            The resource name of the rule set. Managed internally. Format: projects/{project_number}/locations/{location}/ruleSet/{rule_set_id}. The name is ignored when creating a rule set.

        rules : typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1Rule]]
            List of rules given by the customer.

        source : typing.Optional[str]
            Source of the rules i.e., customer name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudContentwarehouseV1RuleSet]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/ruleSets",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "description": description,
                "name": name,
                "rules": convert_and_respect_annotation_metadata(
                    object_=rules, annotation=typing.Sequence[GoogleCloudContentwarehouseV1Rule], direction="write"
                ),
                "source": source,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1RuleSet,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1RuleSet,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_synonym_sets_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudContentwarehouseV1ListSynonymSetsResponse]:
        """
        Returns all SynonymSets (for all contexts) for the specified location.

        Parameters
        ----------
        parent : str
            Required. The parent name. Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        page_size : typing.Optional[int]
            The maximum number of synonymSets to return. The service may return fewer than this value. If unspecified, at most 50 rule sets will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000.

        page_token : typing.Optional[str]
            A page token, received from a previous `ListSynonymSets` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListSynonymSets` must match the call that provided the page token.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudContentwarehouseV1ListSynonymSetsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/synonymSets",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "pageSize": page_size,
                "pageToken": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1ListSynonymSetsResponse,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1ListSynonymSetsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_synonym_sets_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        context: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        synonyms: typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1SynonymSetSynonym]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudContentwarehouseV1SynonymSet]:
        """
        Creates a SynonymSet for a single context. Throws an ALREADY_EXISTS exception if a synonymset already exists for the context.

        Parameters
        ----------
        parent : str
            Required. The parent name. Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        context : typing.Optional[str]
            This is a freeform field. Example contexts can be "sales," "engineering," "real estate," "accounting," etc. The context can be supplied during search requests.

        name : typing.Optional[str]
            The resource name of the SynonymSet This is mandatory for google.api.resource. Format: projects/{project_number}/locations/{location}/synonymSets/{context}.

        synonyms : typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1SynonymSetSynonym]]
            List of Synonyms for the context.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudContentwarehouseV1SynonymSet]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/synonymSets",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "context": context,
                "name": name,
                "synonyms": convert_and_respect_annotation_metadata(
                    object_=synonyms,
                    annotation=typing.Sequence[GoogleCloudContentwarehouseV1SynonymSetSynonym],
                    direction="write",
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1SynonymSet,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1SynonymSet,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_documents_fetch_acl(
        self,
        resource: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsFetchAclRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsFetchAclRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        project_owner: typing.Optional[bool] = OMIT,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudContentwarehouseV1FetchAclResponse]:
        """
        Gets the access control policy for a resource. Returns NOT_FOUND error if the resource does not exist. Returns an empty policy if the resource exists but does not have a policy set.

        Parameters
        ----------
        resource : str
            Required. REQUIRED: The resource for which the policy is being requested. Format for document: projects/{project_number}/locations/{location}/documents/{document_id}. Format for collection: projects/{project_number}/locations/{location}/collections/{collection_id}. Format for project: projects/{project_number}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsFetchAclRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsFetchAclRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        project_owner : typing.Optional[bool]
            For Get Project ACL only. Authorization check for end user will be ignored when project_owner=true.

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the end user, used to enforce access control for the service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudContentwarehouseV1FetchAclResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(resource)}:fetchAcl",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "projectOwner": project_owner,
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1FetchAclResponse,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1FetchAclResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def contentwarehouse_projects_locations_documents_set_acl(
        self,
        resource: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsSetAclRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsSetAclRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        policy: typing.Optional[GoogleIamV1Policy] = OMIT,
        project_owner: typing.Optional[bool] = OMIT,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudContentwarehouseV1SetAclResponse]:
        """
        Sets the access control policy for a resource. Replaces any existing policy.

        Parameters
        ----------
        resource : str
            Required. REQUIRED: The resource for which the policy is being requested. Format for document: projects/{project_number}/locations/{location}/documents/{document_id}. Format for collection: projects/{project_number}/locations/{location}/collections/{collection_id}. Format for project: projects/{project_number}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsSetAclRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsSetAclRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        policy : typing.Optional[GoogleIamV1Policy]
            Required. REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. This refers to an Identity and Access (IAM) policy, which specifies access controls for the Document. You can set ACL with condition for projects only. Supported operators are: `=`, `!=`, `<`, `<=`, `>`, and `>=` where the left of the operator is `DocumentSchemaId` or property name and the right of the operator is a number or a quoted string. You must escape backslash (\\\\) and quote (\\") characters. Boolean expressions (AND/OR) are supported up to 3 levels of nesting (for example, "((A AND B AND C) OR D) AND E"), a maximum of 10 comparisons are allowed in the expression. The expression must be < 6000 bytes in length. Sample condition: `"DocumentSchemaId = \\"some schema id\\" OR SchemaId.floatPropertyName >= 10"`

        project_owner : typing.Optional[bool]
            For Set Project ACL only. Authorization check for end user will be ignored when project_owner=true.

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the end user, used to enforce access control for the service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudContentwarehouseV1SetAclResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(resource)}:setAcl",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "policy": convert_and_respect_annotation_metadata(
                    object_=policy, annotation=GoogleIamV1Policy, direction="write"
                ),
                "projectOwner": project_owner,
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1SetAclResponse,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1SetAclResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawProjectsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def contentwarehouse_projects_locations_get_status(
        self,
        location: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsGetStatusRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsGetStatusRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudContentwarehouseV1ProjectStatus]:
        """
        Get the project status.

        Parameters
        ----------
        location : str
            Required. The location to be queried Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsGetStatusRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsGetStatusRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudContentwarehouseV1ProjectStatus]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(location)}:getStatus",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1ProjectStatus,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1ProjectStatus,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_initialize(
        self,
        location: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsInitializeRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsInitializeRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        access_control_mode: typing.Optional[
            GoogleCloudContentwarehouseV1InitializeProjectRequestAccessControlMode
        ] = OMIT,
        database_type: typing.Optional[GoogleCloudContentwarehouseV1InitializeProjectRequestDatabaseType] = OMIT,
        document_creator_default_role: typing.Optional[
            GoogleCloudContentwarehouseV1InitializeProjectRequestDocumentCreatorDefaultRole
        ] = OMIT,
        enable_cal_user_email_logging: typing.Optional[bool] = OMIT,
        kms_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleLongrunningOperation]:
        """
        Provisions resources for given tenant project. Returns a long running operation.

        Parameters
        ----------
        location : str
            Required. The location to be initialized Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsInitializeRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsInitializeRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        access_control_mode : typing.Optional[GoogleCloudContentwarehouseV1InitializeProjectRequestAccessControlMode]
            Required. The access control mode for accessing the customer data

        database_type : typing.Optional[GoogleCloudContentwarehouseV1InitializeProjectRequestDatabaseType]
            Required. The type of database used to store customer data

        document_creator_default_role : typing.Optional[GoogleCloudContentwarehouseV1InitializeProjectRequestDocumentCreatorDefaultRole]
            Optional. The default role for the person who create a document.

        enable_cal_user_email_logging : typing.Optional[bool]
            Optional. Whether to enable CAL user email logging.

        kms_key : typing.Optional[str]
            Optional. The KMS key used for CMEK encryption. It is required that the kms key is in the same region as the endpoint. The same key will be used for all provisioned resources, if encryption is available. If the kms_key is left empty, no encryption will be enforced.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleLongrunningOperation]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(location)}:initialize",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "accessControlMode": access_control_mode,
                "databaseType": database_type,
                "documentCreatorDefaultRole": document_creator_default_role,
                "enableCalUserEmailLogging": enable_cal_user_email_logging,
                "kmsKey": kms_key,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleLongrunningOperation,
                    parse_obj_as(
                        type_=GoogleLongrunningOperation,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_synonym_sets_get(
        self,
        name: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsGetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsGetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudContentwarehouseV1SynonymSet]:
        """
        Gets a SynonymSet for a particular context. Throws a NOT_FOUND exception if the Synonymset does not exist

        Parameters
        ----------
        name : str
            Required. The name of the synonymSet to retrieve Format: projects/{project_number}/locations/{location}/synonymSets/{context}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsGetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsGetRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudContentwarehouseV1SynonymSet]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1SynonymSet,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1SynonymSet,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_synonym_sets_delete(
        self,
        name: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleProtobufEmpty]:
        """
        Deletes a SynonymSet for a given context. Throws a NOT_FOUND exception if the SynonymSet is not found.

        Parameters
        ----------
        name : str
            Required. The name of the synonymSet to delete Format: projects/{project_number}/locations/{location}/synonymSets/{context}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleProtobufEmpty]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}",
            method="DELETE",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleProtobufEmpty,
                    parse_obj_as(
                        type_=GoogleProtobufEmpty,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_synonym_sets_patch(
        self,
        name_: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsPatchRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsPatchRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        context: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        synonyms: typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1SynonymSetSynonym]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudContentwarehouseV1SynonymSet]:
        """
        Remove the existing SynonymSet for the context and replaces it with a new one. Throws a NOT_FOUND exception if the SynonymSet is not found.

        Parameters
        ----------
        name_ : str
            Required. The name of the synonymSet to update Format: projects/{project_number}/locations/{location}/synonymSets/{context}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsPatchRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsPatchRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        context : typing.Optional[str]
            This is a freeform field. Example contexts can be "sales," "engineering," "real estate," "accounting," etc. The context can be supplied during search requests.

        name : typing.Optional[str]
            The resource name of the SynonymSet This is mandatory for google.api.resource. Format: projects/{project_number}/locations/{location}/synonymSets/{context}.

        synonyms : typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1SynonymSetSynonym]]
            List of Synonyms for the context.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudContentwarehouseV1SynonymSet]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name_)}",
            method="PATCH",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "context": context,
                "name": name,
                "synonyms": convert_and_respect_annotation_metadata(
                    object_=synonyms,
                    annotation=typing.Sequence[GoogleCloudContentwarehouseV1SynonymSetSynonym],
                    direction="write",
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1SynonymSet,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1SynonymSet,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_documents_reference_id_delete(
        self,
        name: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleProtobufEmpty]:
        """
        Deletes a document. Returns NOT_FOUND if the document does not exist.

        Parameters
        ----------
        name : str
            Required. The name of the document to delete. Format: projects/{project_number}/locations/{location}/documents/{document_id} or projects/{project_number}/locations/{location}/documents/referenceId/{reference_id}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the end user, used to enforce access control for the service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleProtobufEmpty]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:delete",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleProtobufEmpty,
                    parse_obj_as(
                        type_=GoogleProtobufEmpty,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_documents_reference_id_get(
        self,
        name: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudContentwarehouseV1Document]:
        """
        Gets a document. Returns NOT_FOUND if the document does not exist.

        Parameters
        ----------
        name : str
            Required. The name of the document to retrieve. Format: projects/{project_number}/locations/{location}/documents/{document_id} or projects/{project_number}/locations/{location}/documents/referenceId/{reference_id}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the end user, used to enforce access control for the service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudContentwarehouseV1Document]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:get",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1Document,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1Document,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_documents_lock(
        self,
        name: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsLockRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsLockRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        collection_id: typing.Optional[str] = OMIT,
        locking_user: typing.Optional[GoogleCloudContentwarehouseV1UserInfo] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudContentwarehouseV1Document]:
        """
        Lock the document so the document cannot be updated by other users.

        Parameters
        ----------
        name : str
            Required. The name of the document to lock. Format: projects/{project_number}/locations/{location}/documents/{document}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsLockRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsLockRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        collection_id : typing.Optional[str]
            The collection the document connects to.

        locking_user : typing.Optional[GoogleCloudContentwarehouseV1UserInfo]
            The user information who locks the document.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudContentwarehouseV1Document]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:lock",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "collectionId": collection_id,
                "lockingUser": convert_and_respect_annotation_metadata(
                    object_=locking_user, annotation=GoogleCloudContentwarehouseV1UserInfo, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1Document,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1Document,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_run_pipeline(
        self,
        name: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsRunPipelineRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsRunPipelineRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        export_cdw_pipeline: typing.Optional[GoogleCloudContentwarehouseV1ExportToCdwPipeline] = OMIT,
        gcs_ingest_pipeline: typing.Optional[GoogleCloudContentwarehouseV1GcsIngestPipeline] = OMIT,
        gcs_ingest_with_doc_ai_processors_pipeline: typing.Optional[
            GoogleCloudContentwarehouseV1GcsIngestWithDocAiProcessorsPipeline
        ] = OMIT,
        process_with_doc_ai_pipeline: typing.Optional[GoogleCloudContentwarehouseV1ProcessWithDocAiPipeline] = OMIT,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleLongrunningOperation]:
        """
        Run a predefined pipeline.

        Parameters
        ----------
        name : str
            Required. The resource name which owns the resources of the pipeline. Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsRunPipelineRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsRunPipelineRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        export_cdw_pipeline : typing.Optional[GoogleCloudContentwarehouseV1ExportToCdwPipeline]
            Export docuemnts from Document Warehouse to CDW for training purpose.

        gcs_ingest_pipeline : typing.Optional[GoogleCloudContentwarehouseV1GcsIngestPipeline]
            Cloud Storage ingestion pipeline.

        gcs_ingest_with_doc_ai_processors_pipeline : typing.Optional[GoogleCloudContentwarehouseV1GcsIngestWithDocAiProcessorsPipeline]
            Use DocAI processors to process documents in Cloud Storage and ingest them to Document Warehouse.

        process_with_doc_ai_pipeline : typing.Optional[GoogleCloudContentwarehouseV1ProcessWithDocAiPipeline]
            Use a DocAI processor to process documents in Document Warehouse, and re-ingest the updated results into Document Warehouse.

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the end user, used to enforce access control for the service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleLongrunningOperation]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:runPipeline",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "exportCdwPipeline": convert_and_respect_annotation_metadata(
                    object_=export_cdw_pipeline,
                    annotation=GoogleCloudContentwarehouseV1ExportToCdwPipeline,
                    direction="write",
                ),
                "gcsIngestPipeline": convert_and_respect_annotation_metadata(
                    object_=gcs_ingest_pipeline,
                    annotation=GoogleCloudContentwarehouseV1GcsIngestPipeline,
                    direction="write",
                ),
                "gcsIngestWithDocAiProcessorsPipeline": convert_and_respect_annotation_metadata(
                    object_=gcs_ingest_with_doc_ai_processors_pipeline,
                    annotation=GoogleCloudContentwarehouseV1GcsIngestWithDocAiProcessorsPipeline,
                    direction="write",
                ),
                "processWithDocAiPipeline": convert_and_respect_annotation_metadata(
                    object_=process_with_doc_ai_pipeline,
                    annotation=GoogleCloudContentwarehouseV1ProcessWithDocAiPipeline,
                    direction="write",
                ),
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleLongrunningOperation,
                    parse_obj_as(
                        type_=GoogleLongrunningOperation,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_documents_document_links_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        document_link: typing.Optional[GoogleCloudContentwarehouseV1DocumentLink] = OMIT,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudContentwarehouseV1DocumentLink]:
        """
        Create a link between a source document and a target document.

        Parameters
        ----------
        parent : str
            Required. Parent of the document-link to be created. parent of document-link should be a document. Format: projects/{project_number}/locations/{location}/documents/{source_document_id}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        document_link : typing.Optional[GoogleCloudContentwarehouseV1DocumentLink]
            Required. Document links associated with the source documents (source_document_id).

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the document creator, used to enforce access control for the service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudContentwarehouseV1DocumentLink]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/documentLinks",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "documentLink": convert_and_respect_annotation_metadata(
                    object_=document_link, annotation=GoogleCloudContentwarehouseV1DocumentLink, direction="write"
                ),
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1DocumentLink,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1DocumentLink,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_document_schemas_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudContentwarehouseV1ListDocumentSchemasResponse]:
        """
        Lists document schemas.

        Parameters
        ----------
        parent : str
            Required. The parent, which owns this collection of document schemas. Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        page_size : typing.Optional[int]
            The maximum number of document schemas to return. The service may return fewer than this value. If unspecified, at most 50 document schemas will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000.

        page_token : typing.Optional[str]
            A page token, received from a previous `ListDocumentSchemas` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListDocumentSchemas` must match the call that provided the page token.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudContentwarehouseV1ListDocumentSchemasResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/documentSchemas",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "pageSize": page_size,
                "pageToken": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1ListDocumentSchemasResponse,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1ListDocumentSchemasResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_document_schemas_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        create_time: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        document_is_folder: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        property_definitions: typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1PropertyDefinition]] = OMIT,
        update_time: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudContentwarehouseV1DocumentSchema]:
        """
        Creates a document schema.

        Parameters
        ----------
        parent : str
            Required. The parent name.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        create_time : typing.Optional[str]
            Output only. The time when the document schema is created.

        description : typing.Optional[str]
            Schema description.

        display_name : typing.Optional[str]
            Required. Name of the schema given by the user. Must be unique per project.

        document_is_folder : typing.Optional[bool]
            Document Type, true refers the document is a folder, otherwise it is a typical document.

        name : typing.Optional[str]
            The resource name of the document schema. Format: projects/{project_number}/locations/{location}/documentSchemas/{document_schema_id}. The name is ignored when creating a document schema.

        property_definitions : typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1PropertyDefinition]]
            Document details.

        update_time : typing.Optional[str]
            Output only. The time when the document schema is last updated.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudContentwarehouseV1DocumentSchema]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/documentSchemas",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "createTime": create_time,
                "description": description,
                "displayName": display_name,
                "documentIsFolder": document_is_folder,
                "name": name,
                "propertyDefinitions": convert_and_respect_annotation_metadata(
                    object_=property_definitions,
                    annotation=typing.Sequence[GoogleCloudContentwarehouseV1PropertyDefinition],
                    direction="write",
                ),
                "updateTime": update_time,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1DocumentSchema,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1DocumentSchema,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_documents_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        cloud_ai_document_option: typing.Optional[GoogleCloudContentwarehouseV1CloudAiDocumentOption] = OMIT,
        create_mask: typing.Optional[str] = OMIT,
        document: typing.Optional[GoogleCloudContentwarehouseV1Document] = OMIT,
        policy: typing.Optional[GoogleIamV1Policy] = OMIT,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudContentwarehouseV1CreateDocumentResponse]:
        """
        Creates a document.

        Parameters
        ----------
        parent : str
            Required. The parent name. Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        cloud_ai_document_option : typing.Optional[GoogleCloudContentwarehouseV1CloudAiDocumentOption]
            Request Option for processing Cloud AI Document in Document Warehouse. This field offers limited support for mapping entities from Cloud AI Document to Warehouse Document. Please consult with product team before using this field and other available options.

        create_mask : typing.Optional[str]
            Field mask for creating Document fields. If mask path is empty, it means all fields are masked. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask.

        document : typing.Optional[GoogleCloudContentwarehouseV1Document]
            Required. The document to create.

        policy : typing.Optional[GoogleIamV1Policy]
            Default document policy during creation. This refers to an Identity and Access (IAM) policy, which specifies access controls for the Document. Conditions defined in the policy will be ignored.

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the end user, used to enforce access control for the service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudContentwarehouseV1CreateDocumentResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/documents",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "cloudAiDocumentOption": convert_and_respect_annotation_metadata(
                    object_=cloud_ai_document_option,
                    annotation=GoogleCloudContentwarehouseV1CloudAiDocumentOption,
                    direction="write",
                ),
                "createMask": create_mask,
                "document": convert_and_respect_annotation_metadata(
                    object_=document, annotation=GoogleCloudContentwarehouseV1Document, direction="write"
                ),
                "policy": convert_and_respect_annotation_metadata(
                    object_=policy, annotation=GoogleIamV1Policy, direction="write"
                ),
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1CreateDocumentResponse,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1CreateDocumentResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_documents_search(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsSearchRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsSearchRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        document_query: typing.Optional[GoogleCloudContentwarehouseV1DocumentQuery] = OMIT,
        histogram_queries: typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1HistogramQuery]] = OMIT,
        offset: typing.Optional[int] = OMIT,
        order_by: typing.Optional[str] = OMIT,
        page_size: typing.Optional[int] = OMIT,
        page_token: typing.Optional[str] = OMIT,
        qa_size_limit: typing.Optional[int] = OMIT,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        require_total_size: typing.Optional[bool] = OMIT,
        total_result_size: typing.Optional[GoogleCloudContentwarehouseV1SearchDocumentsRequestTotalResultSize] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudContentwarehouseV1SearchDocumentsResponse]:
        """
        Searches for documents using provided SearchDocumentsRequest. This call only returns documents that the caller has permission to search against.

        Parameters
        ----------
        parent : str
            Required. The parent, which owns this collection of documents. Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsSearchRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsSearchRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        document_query : typing.Optional[GoogleCloudContentwarehouseV1DocumentQuery]
            Query used to search against documents (keyword, filters, etc.).

        histogram_queries : typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1HistogramQuery]]
            An expression specifying a histogram request against matching documents. Expression syntax is an aggregation function call with histogram facets and other options. The following aggregation functions are supported: * `count(string_histogram_facet)`: Count the number of matching entities for each distinct attribute value. Data types: * Histogram facet (aka filterable properties): Facet names with format <schema id>.<facet>. Facets will have the format of: `a-zA-Z`. If the facet is a child facet, then the parent hierarchy needs to be specified separated by dots in the prefix after the schema id. Thus, the format for a multi- level facet is: <schema id>.<parent facet name>. <child facet name>. Example: schema123.root_parent_facet.middle_facet.child_facet * DocumentSchemaId: (with no schema id prefix) to get histograms for each document type (returns the schema id path, e.g. projects/12345/locations/us-west/documentSchemas/abc123). Example expression: * Document type counts: count('DocumentSchemaId') * For schema id, abc123, get the counts for MORTGAGE_TYPE: count('abc123.MORTGAGE_TYPE')

        offset : typing.Optional[int]
            An integer that specifies the current offset (that is, starting result location, amongst the documents deemed by the API as relevant) in search results. This field is only considered if page_token is unset. The maximum allowed value is 5000. Otherwise an error is thrown. For example, 0 means to return results starting from the first matching document, and 10 means to return from the 11th document. This can be used for pagination, (for example, pageSize = 10 and offset = 10 means to return from the second page).

        order_by : typing.Optional[str]
            The criteria determining how search results are sorted. For non-empty query, default is `"relevance desc"`. For empty query, default is `"upload_date desc"`. Supported options are: * `"relevance desc"`: By relevance descending, as determined by the API algorithms. * `"upload_date desc"`: By upload date descending. * `"upload_date"`: By upload date ascending. * `"update_date desc"`: By last updated date descending. * `"update_date"`: By last updated date ascending. * `"retrieval_importance desc"`: By retrieval importance of properties descending. This feature is still under development, please do not use unless otherwise instructed to do so.

        page_size : typing.Optional[int]
            A limit on the number of documents returned in the search results. Increasing this value above the default value of 10 can increase search response time. The value can be between 1 and 100.

        page_token : typing.Optional[str]
            The token specifying the current offset within search results. See SearchDocumentsResponse.next_page_token for an explanation of how to obtain the next set of query results.

        qa_size_limit : typing.Optional[int]
            Experimental, do not use. The limit on the number of documents returned for the question-answering feature. To enable the question-answering feature, set [DocumentQuery].is_nl_query to true.

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the end user, used to enforce access control and improve the search quality of the service.

        require_total_size : typing.Optional[bool]
            Controls if the search document request requires the return of a total size of matched documents. See SearchDocumentsResponse.total_size. Enabling this flag may adversely impact performance. Hint: If this is used with pagination, set this flag on the initial query but set this to false on subsequent page calls (keep the total count locally). Defaults to false.

        total_result_size : typing.Optional[GoogleCloudContentwarehouseV1SearchDocumentsRequestTotalResultSize]
            Controls if the search document request requires the return of a total size of matched documents. See SearchDocumentsResponse.total_size.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudContentwarehouseV1SearchDocumentsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/documents:search",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "documentQuery": convert_and_respect_annotation_metadata(
                    object_=document_query, annotation=GoogleCloudContentwarehouseV1DocumentQuery, direction="write"
                ),
                "histogramQueries": convert_and_respect_annotation_metadata(
                    object_=histogram_queries,
                    annotation=typing.Sequence[GoogleCloudContentwarehouseV1HistogramQuery],
                    direction="write",
                ),
                "offset": offset,
                "orderBy": order_by,
                "pageSize": page_size,
                "pageToken": page_token,
                "qaSizeLimit": qa_size_limit,
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
                "requireTotalSize": require_total_size,
                "totalResultSize": total_result_size,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1SearchDocumentsResponse,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1SearchDocumentsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_documents_linked_sources(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        page_size: typing.Optional[int] = OMIT,
        page_token: typing.Optional[str] = OMIT,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudContentwarehouseV1ListLinkedSourcesResponse]:
        """
        Return all source document-links from the document.

        Parameters
        ----------
        parent : str
            Required. The name of the document, for which all source links are returned. Format: projects/{project_number}/locations/{location}/documents/{source_document_id}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        page_size : typing.Optional[int]
            The maximum number of document-links to return. The service may return fewer than this value. If unspecified, at most 50 document-links will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000.

        page_token : typing.Optional[str]
            A page token, received from a previous `ListLinkedSources` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListLinkedSources` must match the call that provided the page token.

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the document creator, used to enforce access control for the service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudContentwarehouseV1ListLinkedSourcesResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/linkedSources",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "pageSize": page_size,
                "pageToken": page_token,
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1ListLinkedSourcesResponse,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1ListLinkedSourcesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_documents_linked_targets(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudContentwarehouseV1ListLinkedTargetsResponse]:
        """
        Return all target document-links from the document.

        Parameters
        ----------
        parent : str
            Required. The name of the document, for which all target links are returned. Format: projects/{project_number}/locations/{location}/documents/{target_document_id}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the document creator, used to enforce access control for the service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudContentwarehouseV1ListLinkedTargetsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/linkedTargets",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1ListLinkedTargetsResponse,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1ListLinkedTargetsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_rule_sets_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsRuleSetsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsRuleSetsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudContentwarehouseV1ListRuleSetsResponse]:
        """
        Lists rulesets.

        Parameters
        ----------
        parent : str
            Required. The parent, which owns this collection of document. Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsRuleSetsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsRuleSetsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        page_size : typing.Optional[int]
            The maximum number of rule sets to return. The service may return fewer than this value. If unspecified, at most 50 rule sets will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000.

        page_token : typing.Optional[str]
            A page token, received from a previous `ListRuleSets` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListRuleSets` must match the call that provided the page token.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudContentwarehouseV1ListRuleSetsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/ruleSets",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "pageSize": page_size,
                "pageToken": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1ListRuleSetsResponse,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1ListRuleSetsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_rule_sets_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsRuleSetsCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsRuleSetsCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        description: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        rules: typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1Rule]] = OMIT,
        source: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudContentwarehouseV1RuleSet]:
        """
        Creates a ruleset.

        Parameters
        ----------
        parent : str
            Required. The parent name. Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsRuleSetsCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsRuleSetsCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        description : typing.Optional[str]
            Short description of the rule-set.

        name : typing.Optional[str]
            The resource name of the rule set. Managed internally. Format: projects/{project_number}/locations/{location}/ruleSet/{rule_set_id}. The name is ignored when creating a rule set.

        rules : typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1Rule]]
            List of rules given by the customer.

        source : typing.Optional[str]
            Source of the rules i.e., customer name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudContentwarehouseV1RuleSet]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/ruleSets",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "description": description,
                "name": name,
                "rules": convert_and_respect_annotation_metadata(
                    object_=rules, annotation=typing.Sequence[GoogleCloudContentwarehouseV1Rule], direction="write"
                ),
                "source": source,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1RuleSet,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1RuleSet,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_synonym_sets_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudContentwarehouseV1ListSynonymSetsResponse]:
        """
        Returns all SynonymSets (for all contexts) for the specified location.

        Parameters
        ----------
        parent : str
            Required. The parent name. Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        page_size : typing.Optional[int]
            The maximum number of synonymSets to return. The service may return fewer than this value. If unspecified, at most 50 rule sets will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000.

        page_token : typing.Optional[str]
            A page token, received from a previous `ListSynonymSets` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListSynonymSets` must match the call that provided the page token.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudContentwarehouseV1ListSynonymSetsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/synonymSets",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "pageSize": page_size,
                "pageToken": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1ListSynonymSetsResponse,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1ListSynonymSetsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_synonym_sets_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        context: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        synonyms: typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1SynonymSetSynonym]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudContentwarehouseV1SynonymSet]:
        """
        Creates a SynonymSet for a single context. Throws an ALREADY_EXISTS exception if a synonymset already exists for the context.

        Parameters
        ----------
        parent : str
            Required. The parent name. Format: projects/{project_number}/locations/{location}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        context : typing.Optional[str]
            This is a freeform field. Example contexts can be "sales," "engineering," "real estate," "accounting," etc. The context can be supplied during search requests.

        name : typing.Optional[str]
            The resource name of the SynonymSet This is mandatory for google.api.resource. Format: projects/{project_number}/locations/{location}/synonymSets/{context}.

        synonyms : typing.Optional[typing.Sequence[GoogleCloudContentwarehouseV1SynonymSetSynonym]]
            List of Synonyms for the context.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudContentwarehouseV1SynonymSet]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/synonymSets",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "context": context,
                "name": name,
                "synonyms": convert_and_respect_annotation_metadata(
                    object_=synonyms,
                    annotation=typing.Sequence[GoogleCloudContentwarehouseV1SynonymSetSynonym],
                    direction="write",
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1SynonymSet,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1SynonymSet,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_documents_fetch_acl(
        self,
        resource: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsFetchAclRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsFetchAclRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        project_owner: typing.Optional[bool] = OMIT,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudContentwarehouseV1FetchAclResponse]:
        """
        Gets the access control policy for a resource. Returns NOT_FOUND error if the resource does not exist. Returns an empty policy if the resource exists but does not have a policy set.

        Parameters
        ----------
        resource : str
            Required. REQUIRED: The resource for which the policy is being requested. Format for document: projects/{project_number}/locations/{location}/documents/{document_id}. Format for collection: projects/{project_number}/locations/{location}/collections/{collection_id}. Format for project: projects/{project_number}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsFetchAclRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsFetchAclRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        project_owner : typing.Optional[bool]
            For Get Project ACL only. Authorization check for end user will be ignored when project_owner=true.

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the end user, used to enforce access control for the service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudContentwarehouseV1FetchAclResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(resource)}:fetchAcl",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "projectOwner": project_owner,
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1FetchAclResponse,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1FetchAclResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def contentwarehouse_projects_locations_documents_set_acl(
        self,
        resource: str,
        *,
        xgafv: typing.Optional[ContentwarehouseProjectsLocationsDocumentsSetAclRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[ContentwarehouseProjectsLocationsDocumentsSetAclRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        policy: typing.Optional[GoogleIamV1Policy] = OMIT,
        project_owner: typing.Optional[bool] = OMIT,
        request_metadata: typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudContentwarehouseV1SetAclResponse]:
        """
        Sets the access control policy for a resource. Replaces any existing policy.

        Parameters
        ----------
        resource : str
            Required. REQUIRED: The resource for which the policy is being requested. Format for document: projects/{project_number}/locations/{location}/documents/{document_id}. Format for collection: projects/{project_number}/locations/{location}/collections/{collection_id}. Format for project: projects/{project_number}.

        xgafv : typing.Optional[ContentwarehouseProjectsLocationsDocumentsSetAclRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[ContentwarehouseProjectsLocationsDocumentsSetAclRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        policy : typing.Optional[GoogleIamV1Policy]
            Required. REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. This refers to an Identity and Access (IAM) policy, which specifies access controls for the Document. You can set ACL with condition for projects only. Supported operators are: `=`, `!=`, `<`, `<=`, `>`, and `>=` where the left of the operator is `DocumentSchemaId` or property name and the right of the operator is a number or a quoted string. You must escape backslash (\\\\) and quote (\\") characters. Boolean expressions (AND/OR) are supported up to 3 levels of nesting (for example, "((A AND B AND C) OR D) AND E"), a maximum of 10 comparisons are allowed in the expression. The expression must be < 6000 bytes in length. Sample condition: `"DocumentSchemaId = \\"some schema id\\" OR SchemaId.floatPropertyName >= 10"`

        project_owner : typing.Optional[bool]
            For Set Project ACL only. Authorization check for end user will be ignored when project_owner=true.

        request_metadata : typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]
            The meta information collected about the end user, used to enforce access control for the service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudContentwarehouseV1SetAclResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(resource)}:setAcl",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "policy": convert_and_respect_annotation_metadata(
                    object_=policy, annotation=GoogleIamV1Policy, direction="write"
                ),
                "projectOwner": project_owner,
                "requestMetadata": convert_and_respect_annotation_metadata(
                    object_=request_metadata, annotation=GoogleCloudContentwarehouseV1RequestMetadata, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudContentwarehouseV1SetAclResponse,
                    parse_obj_as(
                        type_=GoogleCloudContentwarehouseV1SetAclResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
