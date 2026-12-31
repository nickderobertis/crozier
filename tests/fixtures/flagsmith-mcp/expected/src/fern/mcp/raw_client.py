

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..types.change_request_approval import ChangeRequestApproval
from ..types.change_request_create import ChangeRequestCreate
from ..types.change_request_group_assignment import ChangeRequestGroupAssignment
from ..types.change_request_list import ChangeRequestList
from ..types.create_change_request_feature_state import CreateChangeRequestFeatureState
from ..types.custom_create_segment_override_feature_segment import CustomCreateSegmentOverrideFeatureSegment
from ..types.custom_environment_feature_version_feature_state import CustomEnvironmentFeatureVersionFeatureState
from ..types.edge_v2migration_status_enum import EdgeV2MigrationStatusEnum
from ..types.environment_feature_version_create import EnvironmentFeatureVersionCreate
from ..types.feature_evaluation_data import FeatureEvaluationData
from ..types.feature_flag_code_references_repository_count import FeatureFlagCodeReferencesRepositoryCount
from ..types.feature_flag_code_references_repository_summary import FeatureFlagCodeReferencesRepositorySummary
from ..types.feature_health_event import FeatureHealthEvent
from ..types.feature_state_serializer_small import FeatureStateSerializerSmall
from ..types.feature_state_value import FeatureStateValue
from ..types.invite import Invite
from ..types.list_feature import ListFeature
from ..types.metadata import Metadata
from ..types.multivariate_feature_option import MultivariateFeatureOption
from ..types.multivariate_feature_option_type import MultivariateFeatureOptionType
from ..types.multivariate_feature_state_value import MultivariateFeatureStateValue
from ..types.nested_multivariate_feature_option import NestedMultivariateFeatureOption
from ..types.organisation_serializer_full import OrganisationSerializerFull
from ..types.paginated_environment_feature_version_list import PaginatedEnvironmentFeatureVersionList
from ..types.paginated_environment_serializer_with_metadata_list import PaginatedEnvironmentSerializerWithMetadataList
from ..types.paginated_feature_external_resource_list import PaginatedFeatureExternalResourceList
from ..types.paginated_invite_list_list import PaginatedInviteListList
from ..types.paginated_list_feature_list import PaginatedListFeatureList
from ..types.paginated_list_user_permission_group_list import PaginatedListUserPermissionGroupList
from ..types.paginated_multivariate_feature_option_list import PaginatedMultivariateFeatureOptionList
from ..types.paginated_organisation_serializer_full_list import PaginatedOrganisationSerializerFullList
from ..types.paginated_project_change_request_list_list import PaginatedProjectChangeRequestListList
from ..types.paginated_release_pipeline_list import PaginatedReleasePipelineList
from ..types.paginated_role_list import PaginatedRoleList
from ..types.paginated_segment_list import PaginatedSegmentList
from ..types.project_list import ProjectList
from ..types.project_retrieve import ProjectRetrieve
from ..types.project_update import ProjectUpdate
from ..types.release_pipeline import ReleasePipeline
from ..types.release_pipeline_detail import ReleasePipelineDetail
from ..types.role_enum import RoleEnum
from ..types.segment import Segment
from ..types.segment_rule import SegmentRule
from ..types.type_d77enum import TypeD77Enum
from ..types.update_feature import UpdateFeature
from ..types.user_list import UserList
from ..types.user_permission_group_summary import UserPermissionGroupSummary
from ..types.version_change_set import VersionChangeSet
from ..types.workflows_error import WorkflowsError
from .types.api_v1projects_features_list_request_sort_direction import ApiV1ProjectsFeaturesListRequestSortDirection
from .types.api_v1projects_features_list_request_sort_field import ApiV1ProjectsFeaturesListRequestSortField
from .types.api_v1projects_features_list_request_tag_strategy import ApiV1ProjectsFeaturesListRequestTagStrategy
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawMcpClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def api_v1environments_list(
        self,
        *,
        page: typing.Optional[int] = None,
        project: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedEnvironmentSerializerWithMetadataList]:
        """
        Parameters
        ----------
        page : typing.Optional[int]
            A page number within the paginated result set.

        project : typing.Optional[int]
            ID of the project to filter by.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedEnvironmentSerializerWithMetadataList]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/environments/",
            method="GET",
            params={
                "page": page,
                "project": project,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedEnvironmentSerializerWithMetadataList,
                    parse_obj_as(
                        type_=PaginatedEnvironmentSerializerWithMetadataList,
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

    def api_v1environments_create_change_request_create(
        self,
        environment_api_key: str,
        *,
        title: str,
        feature_states: typing.Sequence[CreateChangeRequestFeatureState],
        id: typing.Optional[int] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        deleted_at: typing.Optional[dt.datetime] = OMIT,
        environment: typing.Optional[int] = OMIT,
        committed_at: typing.Optional[dt.datetime] = OMIT,
        approvals: typing.Optional[typing.Sequence[ChangeRequestApproval]] = OMIT,
        user: typing.Optional[int] = OMIT,
        committed_by: typing.Optional[int] = OMIT,
        group_assignments: typing.Optional[typing.Sequence[ChangeRequestGroupAssignment]] = OMIT,
        environment_feature_versions: typing.Optional[typing.Sequence[str]] = OMIT,
        change_sets: typing.Optional[typing.Sequence[VersionChangeSet]] = OMIT,
        ignore_conflicts: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ChangeRequestCreate]:
        """
        Parameters
        ----------
        environment_api_key : str

        title : str

        feature_states : typing.Sequence[CreateChangeRequestFeatureState]

        id : typing.Optional[int]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        description : typing.Optional[str]

        deleted_at : typing.Optional[dt.datetime]

        environment : typing.Optional[int]

        committed_at : typing.Optional[dt.datetime]

        approvals : typing.Optional[typing.Sequence[ChangeRequestApproval]]

        user : typing.Optional[int]

        committed_by : typing.Optional[int]

        group_assignments : typing.Optional[typing.Sequence[ChangeRequestGroupAssignment]]

        environment_feature_versions : typing.Optional[typing.Sequence[str]]

        change_sets : typing.Optional[typing.Sequence[VersionChangeSet]]

        ignore_conflicts : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ChangeRequestCreate]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/environments/{encode_path_param(environment_api_key)}/create-change-request/",
            method="POST",
            json={
                "id": id,
                "created_at": created_at,
                "updated_at": updated_at,
                "title": title,
                "description": description,
                "feature_states": convert_and_respect_annotation_metadata(
                    object_=feature_states,
                    annotation=typing.Sequence[CreateChangeRequestFeatureState],
                    direction="write",
                ),
                "deleted_at": deleted_at,
                "environment": environment,
                "committed_at": committed_at,
                "approvals": convert_and_respect_annotation_metadata(
                    object_=approvals, annotation=typing.Sequence[ChangeRequestApproval], direction="write"
                ),
                "user": user,
                "committed_by": committed_by,
                "group_assignments": convert_and_respect_annotation_metadata(
                    object_=group_assignments,
                    annotation=typing.Sequence[ChangeRequestGroupAssignment],
                    direction="write",
                ),
                "environment_feature_versions": environment_feature_versions,
                "change_sets": convert_and_respect_annotation_metadata(
                    object_=change_sets,
                    annotation=typing.Optional[typing.Sequence[VersionChangeSet]],
                    direction="write",
                ),
                "ignore_conflicts": ignore_conflicts,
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
                    ChangeRequestCreate,
                    parse_obj_as(
                        type_=ChangeRequestCreate,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        WorkflowsError,
                        parse_obj_as(
                            type_=WorkflowsError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def api_v1environments_list_change_requests_retrieve(
        self,
        environment_api_key: str,
        *,
        committed: typing.Optional[bool] = None,
        feature_id: typing.Optional[int] = None,
        live_from_after: typing.Optional[dt.datetime] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        segment_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ChangeRequestList]:
        """
        Parameters
        ----------
        environment_api_key : str

        committed : typing.Optional[bool]
            Filter on the committed status of a change request.

        feature_id : typing.Optional[int]
            Filter for a particular feature.

        live_from_after : typing.Optional[dt.datetime]
            Filter change requests due to go live after this datetime.

        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        search : typing.Optional[str]
            Fuzzy search across Change Request titles.

        segment_id : typing.Optional[int]
            Filter change requests which match a specific segment id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ChangeRequestList]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/environments/{encode_path_param(environment_api_key)}/list-change-requests/",
            method="GET",
            params={
                "committed": committed,
                "feature_id": feature_id,
                "live_from_after": serialize_datetime(live_from_after) if live_from_after is not None else None,
                "page": page,
                "page_size": page_size,
                "search": search,
                "segment_id": segment_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ChangeRequestList,
                    parse_obj_as(
                        type_=ChangeRequestList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        WorkflowsError,
                        parse_obj_as(
                            type_=WorkflowsError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def api_v1environments_features_versions_list(
        self,
        environment_pk: int,
        feature_pk: int,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedEnvironmentFeatureVersionList]:
        """
        Parameters
        ----------
        environment_pk : int

        feature_pk : int

        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedEnvironmentFeatureVersionList]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/environments/{encode_path_param(environment_pk)}/features/{encode_path_param(feature_pk)}/versions/",
            method="GET",
            params={
                "page": page,
                "page_size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedEnvironmentFeatureVersionList,
                    parse_obj_as(
                        type_=PaginatedEnvironmentFeatureVersionList,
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

    def api_v1environments_features_versions_create(
        self,
        environment_pk: int,
        feature_pk: int,
        *,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        published: typing.Optional[bool] = OMIT,
        live_from: typing.Optional[dt.datetime] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        is_live: typing.Optional[bool] = OMIT,
        published_by: typing.Optional[int] = OMIT,
        created_by: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        feature_states_to_create: typing.Optional[typing.Sequence[CustomEnvironmentFeatureVersionFeatureState]] = OMIT,
        feature_states_to_update: typing.Optional[typing.Sequence[CustomEnvironmentFeatureVersionFeatureState]] = OMIT,
        segment_ids_to_delete_overrides: typing.Optional[typing.Sequence[int]] = OMIT,
        publish_immediately: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EnvironmentFeatureVersionCreate]:
        """
        Parameters
        ----------
        environment_pk : int

        feature_pk : int

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        published : typing.Optional[bool]

        live_from : typing.Optional[dt.datetime]

        uuid_ : typing.Optional[str]

        is_live : typing.Optional[bool]

        published_by : typing.Optional[int]

        created_by : typing.Optional[int]

        description : typing.Optional[str]

        feature_states_to_create : typing.Optional[typing.Sequence[CustomEnvironmentFeatureVersionFeatureState]]
            Array of feature states that will be created in the new version. Note: these can only include segment overrides.

        feature_states_to_update : typing.Optional[typing.Sequence[CustomEnvironmentFeatureVersionFeatureState]]
            Array of feature states to update in the new version.

        segment_ids_to_delete_overrides : typing.Optional[typing.Sequence[int]]
            List of segment ids for which the segment overrides will be removed in the new version.

        publish_immediately : typing.Optional[bool]
            Boolean to confirm whether the new version should be publish immediately or not.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EnvironmentFeatureVersionCreate]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/environments/{encode_path_param(environment_pk)}/features/{encode_path_param(feature_pk)}/versions/",
            method="POST",
            json={
                "created_at": created_at,
                "updated_at": updated_at,
                "published": published,
                "live_from": live_from,
                "uuid": uuid_,
                "is_live": is_live,
                "published_by": published_by,
                "created_by": created_by,
                "description": description,
                "feature_states_to_create": convert_and_respect_annotation_metadata(
                    object_=feature_states_to_create,
                    annotation=typing.Optional[typing.Sequence[CustomEnvironmentFeatureVersionFeatureState]],
                    direction="write",
                ),
                "feature_states_to_update": convert_and_respect_annotation_metadata(
                    object_=feature_states_to_update,
                    annotation=typing.Optional[typing.Sequence[CustomEnvironmentFeatureVersionFeatureState]],
                    direction="write",
                ),
                "segment_ids_to_delete_overrides": segment_ids_to_delete_overrides,
                "publish_immediately": publish_immediately,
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
                    EnvironmentFeatureVersionCreate,
                    parse_obj_as(
                        type_=EnvironmentFeatureVersionCreate,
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

    def api_v1environments_features_versions_featurestates_list(
        self,
        environment_pk: int,
        feature_pk: int,
        environment_feature_version_pk: typing.Optional[str],
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[CustomEnvironmentFeatureVersionFeatureState]]:
        """
        Parameters
        ----------
        environment_pk : int

        feature_pk : int

        environment_feature_version_pk : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CustomEnvironmentFeatureVersionFeatureState]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/environments/{encode_path_param(environment_pk)}/features/{encode_path_param(feature_pk)}/versions/{encode_path_param(environment_feature_version_pk)}/featurestates/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomEnvironmentFeatureVersionFeatureState],
                    parse_obj_as(
                        type_=typing.List[CustomEnvironmentFeatureVersionFeatureState],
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

    def api_v1environments_features_versions_featurestates_create(
        self,
        environment_pk: int,
        feature_pk: int,
        environment_feature_version_pk: typing.Optional[str],
        *,
        feature_state_value: FeatureStateValue,
        id: typing.Optional[int] = OMIT,
        feature: typing.Optional[int] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        feature_segment: typing.Optional[CustomCreateSegmentOverrideFeatureSegment] = OMIT,
        deleted_at: typing.Optional[dt.datetime] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        live_from: typing.Optional[dt.datetime] = OMIT,
        environment: typing.Optional[int] = OMIT,
        identity: typing.Optional[int] = OMIT,
        change_request: typing.Optional[int] = OMIT,
        multivariate_feature_state_values: typing.Optional[typing.Sequence[MultivariateFeatureStateValue]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CustomEnvironmentFeatureVersionFeatureState]:
        """
        Parameters
        ----------
        environment_pk : int

        feature_pk : int

        environment_feature_version_pk : typing.Optional[str]

        feature_state_value : FeatureStateValue

        id : typing.Optional[int]

        feature : typing.Optional[int]

        enabled : typing.Optional[bool]

        feature_segment : typing.Optional[CustomCreateSegmentOverrideFeatureSegment]

        deleted_at : typing.Optional[dt.datetime]

        uuid_ : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        live_from : typing.Optional[dt.datetime]

        environment : typing.Optional[int]

        identity : typing.Optional[int]

        change_request : typing.Optional[int]

        multivariate_feature_state_values : typing.Optional[typing.Sequence[MultivariateFeatureStateValue]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomEnvironmentFeatureVersionFeatureState]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/environments/{encode_path_param(environment_pk)}/features/{encode_path_param(feature_pk)}/versions/{encode_path_param(environment_feature_version_pk)}/featurestates/",
            method="POST",
            json={
                "id": id,
                "feature": feature,
                "enabled": enabled,
                "feature_state_value": convert_and_respect_annotation_metadata(
                    object_=feature_state_value, annotation=FeatureStateValue, direction="write"
                ),
                "feature_segment": convert_and_respect_annotation_metadata(
                    object_=feature_segment,
                    annotation=typing.Optional[CustomCreateSegmentOverrideFeatureSegment],
                    direction="write",
                ),
                "deleted_at": deleted_at,
                "uuid": uuid_,
                "created_at": created_at,
                "updated_at": updated_at,
                "live_from": live_from,
                "environment": environment,
                "identity": identity,
                "change_request": change_request,
                "multivariate_feature_state_values": convert_and_respect_annotation_metadata(
                    object_=multivariate_feature_state_values,
                    annotation=typing.Sequence[MultivariateFeatureStateValue],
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
                    CustomEnvironmentFeatureVersionFeatureState,
                    parse_obj_as(
                        type_=CustomEnvironmentFeatureVersionFeatureState,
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

    def api_v1environments_features_versions_featurestates_update(
        self,
        environment_pk: int,
        feature_pk: int,
        environment_feature_version_pk: typing.Optional[str],
        id_: int,
        *,
        feature_state_value: FeatureStateValue,
        id: typing.Optional[int] = OMIT,
        feature: typing.Optional[int] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        feature_segment: typing.Optional[CustomCreateSegmentOverrideFeatureSegment] = OMIT,
        deleted_at: typing.Optional[dt.datetime] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        live_from: typing.Optional[dt.datetime] = OMIT,
        environment: typing.Optional[int] = OMIT,
        identity: typing.Optional[int] = OMIT,
        change_request: typing.Optional[int] = OMIT,
        multivariate_feature_state_values: typing.Optional[typing.Sequence[MultivariateFeatureStateValue]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CustomEnvironmentFeatureVersionFeatureState]:
        """
        Parameters
        ----------
        environment_pk : int

        feature_pk : int

        environment_feature_version_pk : typing.Optional[str]

        id_ : int
            A unique integer value identifying this feature state.

        feature_state_value : FeatureStateValue

        id : typing.Optional[int]

        feature : typing.Optional[int]

        enabled : typing.Optional[bool]

        feature_segment : typing.Optional[CustomCreateSegmentOverrideFeatureSegment]

        deleted_at : typing.Optional[dt.datetime]

        uuid_ : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        live_from : typing.Optional[dt.datetime]

        environment : typing.Optional[int]

        identity : typing.Optional[int]

        change_request : typing.Optional[int]

        multivariate_feature_state_values : typing.Optional[typing.Sequence[MultivariateFeatureStateValue]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomEnvironmentFeatureVersionFeatureState]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/environments/{encode_path_param(environment_pk)}/features/{encode_path_param(feature_pk)}/versions/{encode_path_param(environment_feature_version_pk)}/featurestates/{encode_path_param(id_)}/",
            method="PUT",
            json={
                "id": id,
                "feature": feature,
                "enabled": enabled,
                "feature_state_value": convert_and_respect_annotation_metadata(
                    object_=feature_state_value, annotation=FeatureStateValue, direction="write"
                ),
                "feature_segment": convert_and_respect_annotation_metadata(
                    object_=feature_segment,
                    annotation=typing.Optional[CustomCreateSegmentOverrideFeatureSegment],
                    direction="write",
                ),
                "deleted_at": deleted_at,
                "uuid": uuid_,
                "created_at": created_at,
                "updated_at": updated_at,
                "live_from": live_from,
                "environment": environment,
                "identity": identity,
                "change_request": change_request,
                "multivariate_feature_state_values": convert_and_respect_annotation_metadata(
                    object_=multivariate_feature_state_values,
                    annotation=typing.Sequence[MultivariateFeatureStateValue],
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
                    CustomEnvironmentFeatureVersionFeatureState,
                    parse_obj_as(
                        type_=CustomEnvironmentFeatureVersionFeatureState,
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

    def api_v1organisations_list(
        self, *, page: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PaginatedOrganisationSerializerFullList]:
        """
        Parameters
        ----------
        page : typing.Optional[int]
            A page number within the paginated result set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedOrganisationSerializerFullList]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/organisations/",
            method="GET",
            params={
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedOrganisationSerializerFullList,
                    parse_obj_as(
                        type_=PaginatedOrganisationSerializerFullList,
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

    def api_v1organisations_groups_list(
        self,
        organisation_pk: int,
        *,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedListUserPermissionGroupList]:
        """
        Parameters
        ----------
        organisation_pk : int

        page : typing.Optional[int]
            A page number within the paginated result set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedListUserPermissionGroupList]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/organisations/{encode_path_param(organisation_pk)}/groups/",
            method="GET",
            params={
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedListUserPermissionGroupList,
                    parse_obj_as(
                        type_=PaginatedListUserPermissionGroupList,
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

    def api_v1organisations_invites_list(
        self,
        organisation_pk: int,
        *,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedInviteListList]:
        """
        Parameters
        ----------
        organisation_pk : int

        page : typing.Optional[int]
            A page number within the paginated result set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedInviteListList]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/organisations/{encode_path_param(organisation_pk)}/invites/",
            method="GET",
            params={
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedInviteListList,
                    parse_obj_as(
                        type_=PaginatedInviteListList,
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

    def api_v1organisations_invites_create(
        self,
        organisation_pk: int,
        *,
        email: str,
        id: typing.Optional[int] = OMIT,
        role: typing.Optional[RoleEnum] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        permission_groups: typing.Optional[typing.Sequence[typing.Optional[int]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Invite]:
        """
        Parameters
        ----------
        organisation_pk : int

        email : str

        id : typing.Optional[int]

        role : typing.Optional[RoleEnum]

        date_created : typing.Optional[dt.datetime]

        permission_groups : typing.Optional[typing.Sequence[typing.Optional[int]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Invite]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/organisations/{encode_path_param(organisation_pk)}/invites/",
            method="POST",
            json={
                "id": id,
                "email": email,
                "role": role,
                "date_created": date_created,
                "permission_groups": permission_groups,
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
                    Invite,
                    parse_obj_as(
                        type_=Invite,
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

    def api_v1organisations_roles_list(
        self,
        organisation_pk: str,
        *,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedRoleList]:
        """
        Parameters
        ----------
        organisation_pk : str

        page : typing.Optional[int]
            A page number within the paginated result set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedRoleList]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/organisations/{encode_path_param(organisation_pk)}/roles/",
            method="GET",
            params={
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedRoleList,
                    parse_obj_as(
                        type_=PaginatedRoleList,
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

    def api_v1organisations_projects_retrieve(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OrganisationSerializerFull]:
        """
        Parameters
        ----------
        id : int
            A unique integer value identifying this organisation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrganisationSerializerFull]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/organisations/{encode_path_param(id)}/projects/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrganisationSerializerFull,
                    parse_obj_as(
                        type_=OrganisationSerializerFull,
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

    def api_v1projects_retrieve(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProjectRetrieve]:
        """
        Parameters
        ----------
        id : int
            A unique integer value identifying this project.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProjectRetrieve]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(id)}/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProjectRetrieve,
                    parse_obj_as(
                        type_=ProjectRetrieve,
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

    def api_v1projects_update(
        self,
        id_: int,
        *,
        name: str,
        id: typing.Optional[int] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        organisation: typing.Optional[int] = OMIT,
        hide_disabled_flags: typing.Optional[bool] = OMIT,
        enable_dynamo_db: typing.Optional[bool] = OMIT,
        migration_status: typing.Optional[str] = OMIT,
        use_edge_identities: typing.Optional[bool] = OMIT,
        prevent_flag_defaults: typing.Optional[bool] = OMIT,
        enable_realtime_updates: typing.Optional[bool] = OMIT,
        only_allow_lower_case_feature_names: typing.Optional[bool] = OMIT,
        feature_name_regex: typing.Optional[str] = OMIT,
        show_edge_identity_overrides_for_feature: typing.Optional[bool] = OMIT,
        stale_flags_limit_days: typing.Optional[int] = OMIT,
        edge_v2migration_status: typing.Optional[EdgeV2MigrationStatusEnum] = OMIT,
        minimum_change_request_approvals: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProjectUpdate]:
        """
        Parameters
        ----------
        id_ : int
            A unique integer value identifying this project.

        name : str

        id : typing.Optional[int]

        uuid_ : typing.Optional[str]

        organisation : typing.Optional[int]

        hide_disabled_flags : typing.Optional[bool]
            If true will exclude flags from SDK which are disabled

        enable_dynamo_db : typing.Optional[bool]
            If true will sync environment data with dynamodb and allow access to dynamodb identities

        migration_status : typing.Optional[str]
            Edge migration status of the project; can be one of: MIGRATION_SCHEDULED, MIGRATION_COMPLETED, MIGRATION_IN_PROGRESS, MIGRATION_NOT_STARTED, NOT_APPLICABLE

        use_edge_identities : typing.Optional[bool]

        prevent_flag_defaults : typing.Optional[bool]
            Prevent defaults from being set in all environments when creating a feature.

        enable_realtime_updates : typing.Optional[bool]
            Enable this to trigger a realtime(sse) event whenever the value of a flag changes

        only_allow_lower_case_feature_names : typing.Optional[bool]
            Used by UI to validate feature names

        feature_name_regex : typing.Optional[str]
            Used for validating feature names

        show_edge_identity_overrides_for_feature : typing.Optional[bool]

        stale_flags_limit_days : typing.Optional[int]
            Number of days without modification in any environment before a flag is considered stale.

        edge_v2migration_status : typing.Optional[EdgeV2MigrationStatusEnum]
            [Edge V2 migration] Project migration status. Set to `IN_PROGRESS` to trigger migration start.

            * `NOT_STARTED` - Not Started
            * `IN_PROGRESS` - In Progress
            * `COMPLETE` - Complete
            * `INCOMPLETE` - Incomplete (identity overrides skipped)

        minimum_change_request_approvals : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProjectUpdate]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(id_)}/",
            method="PUT",
            json={
                "id": id,
                "uuid": uuid_,
                "name": name,
                "organisation": organisation,
                "hide_disabled_flags": hide_disabled_flags,
                "enable_dynamo_db": enable_dynamo_db,
                "migration_status": migration_status,
                "use_edge_identities": use_edge_identities,
                "prevent_flag_defaults": prevent_flag_defaults,
                "enable_realtime_updates": enable_realtime_updates,
                "only_allow_lower_case_feature_names": only_allow_lower_case_feature_names,
                "feature_name_regex": feature_name_regex,
                "show_edge_identity_overrides_for_feature": show_edge_identity_overrides_for_feature,
                "stale_flags_limit_days": stale_flags_limit_days,
                "edge_v2_migration_status": edge_v2migration_status,
                "minimum_change_request_approvals": minimum_change_request_approvals,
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
                    ProjectUpdate,
                    parse_obj_as(
                        type_=ProjectUpdate,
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

    def api_v1projects_environments_retrieve(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProjectList]:
        """
        Parameters
        ----------
        id : int
            A unique integer value identifying this project.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProjectList]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(id)}/environments/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProjectList,
                    parse_obj_as(
                        type_=ProjectList,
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

    def api_v1projects_change_requests_list(
        self,
        project_pk: str,
        *,
        committed: typing.Optional[bool] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        segment_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedProjectChangeRequestListList]:
        """
        Parameters
        ----------
        project_pk : str

        committed : typing.Optional[bool]
            Filter on the committed status of a change request.

        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        search : typing.Optional[str]
            Fuzzy search across Change Request titles.

        segment_id : typing.Optional[int]
            Filter change requests which match a specific segment id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedProjectChangeRequestListList]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/change-requests/",
            method="GET",
            params={
                "committed": committed,
                "page": page,
                "page_size": page_size,
                "search": search,
                "segment_id": segment_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedProjectChangeRequestListList,
                    parse_obj_as(
                        type_=PaginatedProjectChangeRequestListList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        WorkflowsError,
                        parse_obj_as(
                            type_=WorkflowsError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def api_v1projects_feature_health_events_list(
        self, project_pk: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[FeatureHealthEvent]]:
        """
        Parameters
        ----------
        project_pk : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[FeatureHealthEvent]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/feature-health/events/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FeatureHealthEvent],
                    parse_obj_as(
                        type_=typing.List[FeatureHealthEvent],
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

    def api_v1projects_features_list(
        self,
        project_pk: int,
        *,
        environment: typing.Optional[int] = None,
        group_owners: typing.Optional[str] = None,
        identity: typing.Optional[str] = None,
        is_archived: typing.Optional[bool] = None,
        is_enabled: typing.Optional[bool] = None,
        owners: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        segment: typing.Optional[int] = None,
        sort_direction: typing.Optional[ApiV1ProjectsFeaturesListRequestSortDirection] = None,
        sort_field: typing.Optional[ApiV1ProjectsFeaturesListRequestSortField] = None,
        tag_strategy: typing.Optional[ApiV1ProjectsFeaturesListRequestTagStrategy] = None,
        tags: typing.Optional[str] = None,
        value_search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedListFeatureList]:
        """
        Parameters
        ----------
        project_pk : int
            Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined

        environment : typing.Optional[int]
            Integer ID of the environment to view features in the context of.

        group_owners : typing.Optional[str]
            Comma separated list of group owner ids to filter on

        identity : typing.Optional[str]
            ID of the identity to sort features with identity overrides first.

        is_archived : typing.Optional[bool]

        is_enabled : typing.Optional[bool]
            Boolean value to filter features as enabled or disabled.

        owners : typing.Optional[str]
            Comma separated list of owner ids to filter on

        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        search : typing.Optional[str]

        segment : typing.Optional[int]
            Integer ID of the segment to retrieve segment overrides for.

        sort_direction : typing.Optional[ApiV1ProjectsFeaturesListRequestSortDirection]
            * `ASC` - ASC
            * `DESC` - DESC

        sort_field : typing.Optional[ApiV1ProjectsFeaturesListRequestSortField]
            * `created_date` - created_date
            * `name` - name

        tag_strategy : typing.Optional[ApiV1ProjectsFeaturesListRequestTagStrategy]
            * `UNION` - UNION
            * `INTERSECTION` - INTERSECTION

        tags : typing.Optional[str]
            Comma separated list of tag ids to filter on (AND with INTERSECTION, and OR with UNION via tag_strategy)

        value_search : typing.Optional[str]
            Value of type int, string, or boolean to filter features based on their values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedListFeatureList]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/",
            method="GET",
            params={
                "environment": environment,
                "group_owners": group_owners,
                "identity": identity,
                "is_archived": is_archived,
                "is_enabled": is_enabled,
                "owners": owners,
                "page": page,
                "page_size": page_size,
                "search": search,
                "segment": segment,
                "sort_direction": sort_direction,
                "sort_field": sort_field,
                "tag_strategy": tag_strategy,
                "tags": tags,
                "value_search": value_search,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedListFeatureList,
                    parse_obj_as(
                        type_=PaginatedListFeatureList,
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

    def api_v1projects_features_create(
        self,
        project_pk: int,
        *,
        name: str,
        id: typing.Optional[int] = OMIT,
        type: typing.Optional[TypeD77Enum] = OMIT,
        default_enabled: typing.Optional[bool] = OMIT,
        initial_value: typing.Optional[str] = OMIT,
        created_date: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[int]] = OMIT,
        multivariate_options: typing.Optional[typing.Sequence[NestedMultivariateFeatureOption]] = OMIT,
        is_archived: typing.Optional[bool] = OMIT,
        owners: typing.Optional[typing.Sequence[UserList]] = OMIT,
        group_owners: typing.Optional[typing.Sequence[UserPermissionGroupSummary]] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        project: typing.Optional[int] = OMIT,
        environment_feature_state: typing.Optional[FeatureStateSerializerSmall] = OMIT,
        segment_feature_state: typing.Optional[FeatureStateSerializerSmall] = OMIT,
        num_segment_overrides: typing.Optional[int] = OMIT,
        num_identity_overrides: typing.Optional[int] = OMIT,
        is_num_identity_overrides_complete: typing.Optional[bool] = OMIT,
        is_server_key_only: typing.Optional[bool] = OMIT,
        last_modified_in_any_environment: typing.Optional[dt.datetime] = OMIT,
        last_modified_in_current_environment: typing.Optional[dt.datetime] = OMIT,
        metadata: typing.Optional[typing.Sequence[Metadata]] = OMIT,
        code_references_counts: typing.Optional[typing.Sequence[FeatureFlagCodeReferencesRepositoryCount]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListFeature]:
        """
        Parameters
        ----------
        project_pk : int
            Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined

        name : str

        id : typing.Optional[int]

        type : typing.Optional[TypeD77Enum]

        default_enabled : typing.Optional[bool]

        initial_value : typing.Optional[str]

        created_date : typing.Optional[dt.datetime]

        description : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[int]]

        multivariate_options : typing.Optional[typing.Sequence[NestedMultivariateFeatureOption]]

        is_archived : typing.Optional[bool]

        owners : typing.Optional[typing.Sequence[UserList]]

        group_owners : typing.Optional[typing.Sequence[UserPermissionGroupSummary]]

        uuid_ : typing.Optional[str]

        project : typing.Optional[int]
            Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined

        environment_feature_state : typing.Optional[FeatureStateSerializerSmall]

        segment_feature_state : typing.Optional[FeatureStateSerializerSmall]

        num_segment_overrides : typing.Optional[int]
            Number of segment overrides that exist for the given feature in the environment provided by the `environment` query parameter.

        num_identity_overrides : typing.Optional[int]
            Number of identity overrides that exist for the given feature in the environment provided by the `environment` query parameter. Note: will return null for Edge enabled projects.

        is_num_identity_overrides_complete : typing.Optional[bool]

        is_server_key_only : typing.Optional[bool]

        last_modified_in_any_environment : typing.Optional[dt.datetime]
            Datetime representing the last time that the feature was modified in any environment in the given project. Note: requires feature versioning v2 enabled on the environment.

        last_modified_in_current_environment : typing.Optional[dt.datetime]
            Datetime representing the last time that the feature was modified in any environment in the current environment. Note: requires that the environment query parameter is passed and feature versioning v2 enabled on the environment.

        metadata : typing.Optional[typing.Sequence[Metadata]]

        code_references_counts : typing.Optional[typing.Sequence[FeatureFlagCodeReferencesRepositoryCount]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListFeature]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/",
            method="POST",
            json={
                "id": id,
                "name": name,
                "type": type,
                "default_enabled": default_enabled,
                "initial_value": initial_value,
                "created_date": created_date,
                "description": description,
                "tags": tags,
                "multivariate_options": convert_and_respect_annotation_metadata(
                    object_=multivariate_options,
                    annotation=typing.Sequence[NestedMultivariateFeatureOption],
                    direction="write",
                ),
                "is_archived": is_archived,
                "owners": convert_and_respect_annotation_metadata(
                    object_=owners, annotation=typing.Sequence[UserList], direction="write"
                ),
                "group_owners": convert_and_respect_annotation_metadata(
                    object_=group_owners, annotation=typing.Sequence[UserPermissionGroupSummary], direction="write"
                ),
                "uuid": uuid_,
                "project": project,
                "environment_feature_state": convert_and_respect_annotation_metadata(
                    object_=environment_feature_state,
                    annotation=typing.Optional[FeatureStateSerializerSmall],
                    direction="write",
                ),
                "segment_feature_state": convert_and_respect_annotation_metadata(
                    object_=segment_feature_state,
                    annotation=typing.Optional[FeatureStateSerializerSmall],
                    direction="write",
                ),
                "num_segment_overrides": num_segment_overrides,
                "num_identity_overrides": num_identity_overrides,
                "is_num_identity_overrides_complete": is_num_identity_overrides_complete,
                "is_server_key_only": is_server_key_only,
                "last_modified_in_any_environment": last_modified_in_any_environment,
                "last_modified_in_current_environment": last_modified_in_current_environment,
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=typing.Sequence[Metadata], direction="write"
                ),
                "code_references_counts": convert_and_respect_annotation_metadata(
                    object_=code_references_counts,
                    annotation=typing.Sequence[FeatureFlagCodeReferencesRepositoryCount],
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
                    ListFeature,
                    parse_obj_as(
                        type_=ListFeature,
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

    def api_v1projects_features_code_references_retrieve(
        self, project_pk: int, feature_pk: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FeatureFlagCodeReferencesRepositorySummary]:
        """
        API view to retrieve code references for a specific feature in a project

        Parameters
        ----------
        project_pk : int

        feature_pk : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FeatureFlagCodeReferencesRepositorySummary]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/{encode_path_param(feature_pk)}/code-references/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeatureFlagCodeReferencesRepositorySummary,
                    parse_obj_as(
                        type_=FeatureFlagCodeReferencesRepositorySummary,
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

    def api_v1projects_features_feature_external_resources_list(
        self,
        project_pk: str,
        feature_pk: int,
        *,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedFeatureExternalResourceList]:
        """
        Parameters
        ----------
        project_pk : str

        feature_pk : int

        page : typing.Optional[int]
            A page number within the paginated result set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedFeatureExternalResourceList]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/{encode_path_param(feature_pk)}/feature-external-resources/",
            method="GET",
            params={
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedFeatureExternalResourceList,
                    parse_obj_as(
                        type_=PaginatedFeatureExternalResourceList,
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

    def api_v1projects_features_mv_options_list(
        self,
        project_pk: str,
        feature_pk: int,
        *,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedMultivariateFeatureOptionList]:
        """
        Parameters
        ----------
        project_pk : str

        feature_pk : int

        page : typing.Optional[int]
            A page number within the paginated result set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedMultivariateFeatureOptionList]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/{encode_path_param(feature_pk)}/mv-options/",
            method="GET",
            params={
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedMultivariateFeatureOptionList,
                    parse_obj_as(
                        type_=PaginatedMultivariateFeatureOptionList,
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

    def api_v1projects_features_mv_options_create(
        self,
        project_pk: str,
        feature_pk: int,
        *,
        feature: int,
        id: typing.Optional[int] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        type: typing.Optional[MultivariateFeatureOptionType] = OMIT,
        integer_value: typing.Optional[int] = OMIT,
        string_value: typing.Optional[str] = OMIT,
        boolean_value: typing.Optional[bool] = OMIT,
        default_percentage_allocation: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MultivariateFeatureOption]:
        """
        Parameters
        ----------
        project_pk : str

        feature_pk : int

        feature : int

        id : typing.Optional[int]

        uuid_ : typing.Optional[str]

        type : typing.Optional[MultivariateFeatureOptionType]

        integer_value : typing.Optional[int]

        string_value : typing.Optional[str]

        boolean_value : typing.Optional[bool]

        default_percentage_allocation : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MultivariateFeatureOption]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/{encode_path_param(feature_pk)}/mv-options/",
            method="POST",
            json={
                "id": id,
                "uuid": uuid_,
                "type": convert_and_respect_annotation_metadata(
                    object_=type, annotation=MultivariateFeatureOptionType, direction="write"
                ),
                "integer_value": integer_value,
                "string_value": string_value,
                "boolean_value": boolean_value,
                "default_percentage_allocation": default_percentage_allocation,
                "feature": feature,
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
                    MultivariateFeatureOption,
                    parse_obj_as(
                        type_=MultivariateFeatureOption,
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

    def api_v1projects_features_mv_options_update(
        self,
        project_pk: str,
        feature_pk: int,
        id_: int,
        *,
        feature: int,
        id: typing.Optional[int] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        type: typing.Optional[MultivariateFeatureOptionType] = OMIT,
        integer_value: typing.Optional[int] = OMIT,
        string_value: typing.Optional[str] = OMIT,
        boolean_value: typing.Optional[bool] = OMIT,
        default_percentage_allocation: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MultivariateFeatureOption]:
        """
        Parameters
        ----------
        project_pk : str

        feature_pk : int

        id_ : int
            A unique integer value identifying this multivariate feature option.

        feature : int

        id : typing.Optional[int]

        uuid_ : typing.Optional[str]

        type : typing.Optional[MultivariateFeatureOptionType]

        integer_value : typing.Optional[int]

        string_value : typing.Optional[str]

        boolean_value : typing.Optional[bool]

        default_percentage_allocation : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MultivariateFeatureOption]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/{encode_path_param(feature_pk)}/mv-options/{encode_path_param(id_)}/",
            method="PUT",
            json={
                "id": id,
                "uuid": uuid_,
                "type": convert_and_respect_annotation_metadata(
                    object_=type, annotation=MultivariateFeatureOptionType, direction="write"
                ),
                "integer_value": integer_value,
                "string_value": string_value,
                "boolean_value": boolean_value,
                "default_percentage_allocation": default_percentage_allocation,
                "feature": feature,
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
                    MultivariateFeatureOption,
                    parse_obj_as(
                        type_=MultivariateFeatureOption,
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

    def api_v1projects_features_mv_options_destroy(
        self, project_pk: str, feature_pk: int, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        project_pk : str

        feature_pk : int

        id : int
            A unique integer value identifying this multivariate feature option.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/{encode_path_param(feature_pk)}/mv-options/{encode_path_param(id)}/",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def api_v1projects_features_retrieve(
        self, project_pk: int, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListFeature]:
        """
        Parameters
        ----------
        project_pk : int
            Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined

        id : int
            A unique integer value identifying this feature.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListFeature]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/{encode_path_param(id)}/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListFeature,
                    parse_obj_as(
                        type_=ListFeature,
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

    def api_v1projects_features_update(
        self,
        project_pk: int,
        id_: int,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[TypeD77Enum] = OMIT,
        default_enabled: typing.Optional[bool] = OMIT,
        initial_value: typing.Optional[str] = OMIT,
        created_date: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[int]] = OMIT,
        multivariate_options: typing.Optional[typing.Sequence[NestedMultivariateFeatureOption]] = OMIT,
        is_archived: typing.Optional[bool] = OMIT,
        owners: typing.Optional[typing.Sequence[UserList]] = OMIT,
        group_owners: typing.Optional[typing.Sequence[UserPermissionGroupSummary]] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        project: typing.Optional[int] = OMIT,
        environment_feature_state: typing.Optional[FeatureStateSerializerSmall] = OMIT,
        segment_feature_state: typing.Optional[FeatureStateSerializerSmall] = OMIT,
        num_segment_overrides: typing.Optional[int] = OMIT,
        num_identity_overrides: typing.Optional[int] = OMIT,
        is_num_identity_overrides_complete: typing.Optional[bool] = OMIT,
        is_server_key_only: typing.Optional[bool] = OMIT,
        last_modified_in_any_environment: typing.Optional[dt.datetime] = OMIT,
        last_modified_in_current_environment: typing.Optional[dt.datetime] = OMIT,
        metadata: typing.Optional[typing.Sequence[Metadata]] = OMIT,
        code_references_counts: typing.Optional[typing.Sequence[FeatureFlagCodeReferencesRepositoryCount]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateFeature]:
        """
        Parameters
        ----------
        project_pk : int
            Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined

        id_ : int
            A unique integer value identifying this feature.

        id : typing.Optional[int]

        name : typing.Optional[str]

        type : typing.Optional[TypeD77Enum]

        default_enabled : typing.Optional[bool]

        initial_value : typing.Optional[str]

        created_date : typing.Optional[dt.datetime]

        description : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[int]]

        multivariate_options : typing.Optional[typing.Sequence[NestedMultivariateFeatureOption]]

        is_archived : typing.Optional[bool]

        owners : typing.Optional[typing.Sequence[UserList]]

        group_owners : typing.Optional[typing.Sequence[UserPermissionGroupSummary]]

        uuid_ : typing.Optional[str]

        project : typing.Optional[int]
            Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined

        environment_feature_state : typing.Optional[FeatureStateSerializerSmall]

        segment_feature_state : typing.Optional[FeatureStateSerializerSmall]

        num_segment_overrides : typing.Optional[int]
            Number of segment overrides that exist for the given feature in the environment provided by the `environment` query parameter.

        num_identity_overrides : typing.Optional[int]
            Number of identity overrides that exist for the given feature in the environment provided by the `environment` query parameter. Note: will return null for Edge enabled projects.

        is_num_identity_overrides_complete : typing.Optional[bool]

        is_server_key_only : typing.Optional[bool]

        last_modified_in_any_environment : typing.Optional[dt.datetime]
            Datetime representing the last time that the feature was modified in any environment in the given project. Note: requires feature versioning v2 enabled on the environment.

        last_modified_in_current_environment : typing.Optional[dt.datetime]
            Datetime representing the last time that the feature was modified in any environment in the current environment. Note: requires that the environment query parameter is passed and feature versioning v2 enabled on the environment.

        metadata : typing.Optional[typing.Sequence[Metadata]]

        code_references_counts : typing.Optional[typing.Sequence[FeatureFlagCodeReferencesRepositoryCount]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateFeature]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/{encode_path_param(id_)}/",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "type": type,
                "default_enabled": default_enabled,
                "initial_value": initial_value,
                "created_date": created_date,
                "description": description,
                "tags": tags,
                "multivariate_options": convert_and_respect_annotation_metadata(
                    object_=multivariate_options,
                    annotation=typing.Sequence[NestedMultivariateFeatureOption],
                    direction="write",
                ),
                "is_archived": is_archived,
                "owners": convert_and_respect_annotation_metadata(
                    object_=owners, annotation=typing.Sequence[UserList], direction="write"
                ),
                "group_owners": convert_and_respect_annotation_metadata(
                    object_=group_owners, annotation=typing.Sequence[UserPermissionGroupSummary], direction="write"
                ),
                "uuid": uuid_,
                "project": project,
                "environment_feature_state": convert_and_respect_annotation_metadata(
                    object_=environment_feature_state,
                    annotation=typing.Optional[FeatureStateSerializerSmall],
                    direction="write",
                ),
                "segment_feature_state": convert_and_respect_annotation_metadata(
                    object_=segment_feature_state,
                    annotation=typing.Optional[FeatureStateSerializerSmall],
                    direction="write",
                ),
                "num_segment_overrides": num_segment_overrides,
                "num_identity_overrides": num_identity_overrides,
                "is_num_identity_overrides_complete": is_num_identity_overrides_complete,
                "is_server_key_only": is_server_key_only,
                "last_modified_in_any_environment": last_modified_in_any_environment,
                "last_modified_in_current_environment": last_modified_in_current_environment,
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=typing.Sequence[Metadata], direction="write"
                ),
                "code_references_counts": convert_and_respect_annotation_metadata(
                    object_=code_references_counts,
                    annotation=typing.Sequence[FeatureFlagCodeReferencesRepositoryCount],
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
                    UpdateFeature,
                    parse_obj_as(
                        type_=UpdateFeature,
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

    def api_v1projects_features_evaluation_data_retrieve(
        self,
        project_pk: int,
        id: int,
        *,
        environment_id: int,
        client_application_name: typing.Optional[str] = None,
        client_application_version: typing.Optional[str] = None,
        period: typing.Optional[int] = None,
        user_agent: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FeatureEvaluationData]:
        """
        Parameters
        ----------
        project_pk : int
            Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined

        id : int
            A unique integer value identifying this feature.

        environment_id : int

        client_application_name : typing.Optional[str]

        client_application_version : typing.Optional[str]

        period : typing.Optional[int]
            number of days

        user_agent : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FeatureEvaluationData]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/{encode_path_param(id)}/evaluation-data/",
            method="GET",
            params={
                "client_application_name": client_application_name,
                "client_application_version": client_application_version,
                "environment_id": environment_id,
                "period": period,
                "user_agent": user_agent,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeatureEvaluationData,
                    parse_obj_as(
                        type_=FeatureEvaluationData,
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

    def api_v1projects_release_pipelines_list(
        self,
        project_pk: str,
        *,
        ordering: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedReleasePipelineList]:
        """
        Parameters
        ----------
        project_pk : str

        ordering : typing.Optional[str]
            Which field to use when ordering the results.

        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedReleasePipelineList]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/release-pipelines/",
            method="GET",
            params={
                "ordering": ordering,
                "page": page,
                "page_size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedReleasePipelineList,
                    parse_obj_as(
                        type_=PaginatedReleasePipelineList,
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

    def api_v1projects_release_pipelines_retrieve(
        self, project_pk: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ReleasePipelineDetail]:
        """
        Parameters
        ----------
        project_pk : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReleasePipelineDetail]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/release-pipelines/{encode_path_param(id)}/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReleasePipelineDetail,
                    parse_obj_as(
                        type_=ReleasePipelineDetail,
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

    def api_v1projects_release_pipelines_add_feature_create(
        self,
        project_pk: str,
        id_: str,
        *,
        name: str,
        id: typing.Optional[int] = OMIT,
        project: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        stages_count: typing.Optional[int] = OMIT,
        published_at: typing.Optional[dt.datetime] = OMIT,
        published_by: typing.Optional[int] = OMIT,
        features: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ReleasePipeline]:
        """
        Parameters
        ----------
        project_pk : str

        id_ : str

        name : str

        id : typing.Optional[int]

        project : typing.Optional[int]

        description : typing.Optional[str]

        stages_count : typing.Optional[int]

        published_at : typing.Optional[dt.datetime]

        published_by : typing.Optional[int]

        features : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReleasePipeline]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/release-pipelines/{encode_path_param(id_)}/add-feature/",
            method="POST",
            json={
                "id": id,
                "name": name,
                "project": project,
                "description": description,
                "stages_count": stages_count,
                "published_at": published_at,
                "published_by": published_by,
                "features": features,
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
                    ReleasePipeline,
                    parse_obj_as(
                        type_=ReleasePipeline,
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

    def api_v1projects_segments_list(
        self,
        project_pk: int,
        *,
        identity: typing.Optional[str] = None,
        include_feature_specific: typing.Optional[bool] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        q: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedSegmentList]:
        """
        Parameters
        ----------
        project_pk : int

        identity : typing.Optional[str]
            Optionally provide the id of an identity to get only the segments they match

        include_feature_specific : typing.Optional[bool]

        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        q : typing.Optional[str]
            Search term to find segment with given term in their name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedSegmentList]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/segments/",
            method="GET",
            params={
                "identity": identity,
                "include_feature_specific": include_feature_specific,
                "page": page,
                "page_size": page_size,
                "q": q,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedSegmentList,
                    parse_obj_as(
                        type_=PaginatedSegmentList,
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

    def api_v1projects_segments_create(
        self,
        project_pk: int,
        *,
        name: str,
        project: int,
        rules: typing.Sequence[SegmentRule],
        id: typing.Optional[int] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        feature: typing.Optional[int] = OMIT,
        version_of: typing.Optional[int] = OMIT,
        metadata: typing.Optional[typing.Sequence[Metadata]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Segment]:
        """
        Parameters
        ----------
        project_pk : int

        name : str

        project : int

        rules : typing.Sequence[SegmentRule]

        id : typing.Optional[int]

        uuid_ : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        description : typing.Optional[str]

        feature : typing.Optional[int]

        version_of : typing.Optional[int]

        metadata : typing.Optional[typing.Sequence[Metadata]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Segment]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/segments/",
            method="POST",
            json={
                "id": id,
                "uuid": uuid_,
                "created_at": created_at,
                "updated_at": updated_at,
                "name": name,
                "description": description,
                "project": project,
                "feature": feature,
                "version_of": version_of,
                "rules": convert_and_respect_annotation_metadata(
                    object_=rules, annotation=typing.Sequence[SegmentRule], direction="write"
                ),
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=typing.Sequence[Metadata], direction="write"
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
                    Segment,
                    parse_obj_as(
                        type_=Segment,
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

    def api_v1projects_segments_retrieve(
        self, project_pk: int, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Segment]:
        """
        Parameters
        ----------
        project_pk : int

        id : int
            A unique integer value identifying this segment.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Segment]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/segments/{encode_path_param(id)}/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Segment,
                    parse_obj_as(
                        type_=Segment,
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

    def api_v1projects_segments_update(
        self,
        project_pk: int,
        id_: int,
        *,
        name: str,
        project: int,
        rules: typing.Sequence[SegmentRule],
        id: typing.Optional[int] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        feature: typing.Optional[int] = OMIT,
        version_of: typing.Optional[int] = OMIT,
        metadata: typing.Optional[typing.Sequence[Metadata]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Segment]:
        """
        Parameters
        ----------
        project_pk : int

        id_ : int
            A unique integer value identifying this segment.

        name : str

        project : int

        rules : typing.Sequence[SegmentRule]

        id : typing.Optional[int]

        uuid_ : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        description : typing.Optional[str]

        feature : typing.Optional[int]

        version_of : typing.Optional[int]

        metadata : typing.Optional[typing.Sequence[Metadata]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Segment]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/segments/{encode_path_param(id_)}/",
            method="PUT",
            json={
                "id": id,
                "uuid": uuid_,
                "created_at": created_at,
                "updated_at": updated_at,
                "name": name,
                "description": description,
                "project": project,
                "feature": feature,
                "version_of": version_of,
                "rules": convert_and_respect_annotation_metadata(
                    object_=rules, annotation=typing.Sequence[SegmentRule], direction="write"
                ),
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=typing.Sequence[Metadata], direction="write"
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
                    Segment,
                    parse_obj_as(
                        type_=Segment,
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


class AsyncRawMcpClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def api_v1environments_list(
        self,
        *,
        page: typing.Optional[int] = None,
        project: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedEnvironmentSerializerWithMetadataList]:
        """
        Parameters
        ----------
        page : typing.Optional[int]
            A page number within the paginated result set.

        project : typing.Optional[int]
            ID of the project to filter by.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedEnvironmentSerializerWithMetadataList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/environments/",
            method="GET",
            params={
                "page": page,
                "project": project,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedEnvironmentSerializerWithMetadataList,
                    parse_obj_as(
                        type_=PaginatedEnvironmentSerializerWithMetadataList,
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

    async def api_v1environments_create_change_request_create(
        self,
        environment_api_key: str,
        *,
        title: str,
        feature_states: typing.Sequence[CreateChangeRequestFeatureState],
        id: typing.Optional[int] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        deleted_at: typing.Optional[dt.datetime] = OMIT,
        environment: typing.Optional[int] = OMIT,
        committed_at: typing.Optional[dt.datetime] = OMIT,
        approvals: typing.Optional[typing.Sequence[ChangeRequestApproval]] = OMIT,
        user: typing.Optional[int] = OMIT,
        committed_by: typing.Optional[int] = OMIT,
        group_assignments: typing.Optional[typing.Sequence[ChangeRequestGroupAssignment]] = OMIT,
        environment_feature_versions: typing.Optional[typing.Sequence[str]] = OMIT,
        change_sets: typing.Optional[typing.Sequence[VersionChangeSet]] = OMIT,
        ignore_conflicts: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ChangeRequestCreate]:
        """
        Parameters
        ----------
        environment_api_key : str

        title : str

        feature_states : typing.Sequence[CreateChangeRequestFeatureState]

        id : typing.Optional[int]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        description : typing.Optional[str]

        deleted_at : typing.Optional[dt.datetime]

        environment : typing.Optional[int]

        committed_at : typing.Optional[dt.datetime]

        approvals : typing.Optional[typing.Sequence[ChangeRequestApproval]]

        user : typing.Optional[int]

        committed_by : typing.Optional[int]

        group_assignments : typing.Optional[typing.Sequence[ChangeRequestGroupAssignment]]

        environment_feature_versions : typing.Optional[typing.Sequence[str]]

        change_sets : typing.Optional[typing.Sequence[VersionChangeSet]]

        ignore_conflicts : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ChangeRequestCreate]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/environments/{encode_path_param(environment_api_key)}/create-change-request/",
            method="POST",
            json={
                "id": id,
                "created_at": created_at,
                "updated_at": updated_at,
                "title": title,
                "description": description,
                "feature_states": convert_and_respect_annotation_metadata(
                    object_=feature_states,
                    annotation=typing.Sequence[CreateChangeRequestFeatureState],
                    direction="write",
                ),
                "deleted_at": deleted_at,
                "environment": environment,
                "committed_at": committed_at,
                "approvals": convert_and_respect_annotation_metadata(
                    object_=approvals, annotation=typing.Sequence[ChangeRequestApproval], direction="write"
                ),
                "user": user,
                "committed_by": committed_by,
                "group_assignments": convert_and_respect_annotation_metadata(
                    object_=group_assignments,
                    annotation=typing.Sequence[ChangeRequestGroupAssignment],
                    direction="write",
                ),
                "environment_feature_versions": environment_feature_versions,
                "change_sets": convert_and_respect_annotation_metadata(
                    object_=change_sets,
                    annotation=typing.Optional[typing.Sequence[VersionChangeSet]],
                    direction="write",
                ),
                "ignore_conflicts": ignore_conflicts,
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
                    ChangeRequestCreate,
                    parse_obj_as(
                        type_=ChangeRequestCreate,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        WorkflowsError,
                        parse_obj_as(
                            type_=WorkflowsError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def api_v1environments_list_change_requests_retrieve(
        self,
        environment_api_key: str,
        *,
        committed: typing.Optional[bool] = None,
        feature_id: typing.Optional[int] = None,
        live_from_after: typing.Optional[dt.datetime] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        segment_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ChangeRequestList]:
        """
        Parameters
        ----------
        environment_api_key : str

        committed : typing.Optional[bool]
            Filter on the committed status of a change request.

        feature_id : typing.Optional[int]
            Filter for a particular feature.

        live_from_after : typing.Optional[dt.datetime]
            Filter change requests due to go live after this datetime.

        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        search : typing.Optional[str]
            Fuzzy search across Change Request titles.

        segment_id : typing.Optional[int]
            Filter change requests which match a specific segment id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ChangeRequestList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/environments/{encode_path_param(environment_api_key)}/list-change-requests/",
            method="GET",
            params={
                "committed": committed,
                "feature_id": feature_id,
                "live_from_after": serialize_datetime(live_from_after) if live_from_after is not None else None,
                "page": page,
                "page_size": page_size,
                "search": search,
                "segment_id": segment_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ChangeRequestList,
                    parse_obj_as(
                        type_=ChangeRequestList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        WorkflowsError,
                        parse_obj_as(
                            type_=WorkflowsError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def api_v1environments_features_versions_list(
        self,
        environment_pk: int,
        feature_pk: int,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedEnvironmentFeatureVersionList]:
        """
        Parameters
        ----------
        environment_pk : int

        feature_pk : int

        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedEnvironmentFeatureVersionList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/environments/{encode_path_param(environment_pk)}/features/{encode_path_param(feature_pk)}/versions/",
            method="GET",
            params={
                "page": page,
                "page_size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedEnvironmentFeatureVersionList,
                    parse_obj_as(
                        type_=PaginatedEnvironmentFeatureVersionList,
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

    async def api_v1environments_features_versions_create(
        self,
        environment_pk: int,
        feature_pk: int,
        *,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        published: typing.Optional[bool] = OMIT,
        live_from: typing.Optional[dt.datetime] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        is_live: typing.Optional[bool] = OMIT,
        published_by: typing.Optional[int] = OMIT,
        created_by: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        feature_states_to_create: typing.Optional[typing.Sequence[CustomEnvironmentFeatureVersionFeatureState]] = OMIT,
        feature_states_to_update: typing.Optional[typing.Sequence[CustomEnvironmentFeatureVersionFeatureState]] = OMIT,
        segment_ids_to_delete_overrides: typing.Optional[typing.Sequence[int]] = OMIT,
        publish_immediately: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EnvironmentFeatureVersionCreate]:
        """
        Parameters
        ----------
        environment_pk : int

        feature_pk : int

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        published : typing.Optional[bool]

        live_from : typing.Optional[dt.datetime]

        uuid_ : typing.Optional[str]

        is_live : typing.Optional[bool]

        published_by : typing.Optional[int]

        created_by : typing.Optional[int]

        description : typing.Optional[str]

        feature_states_to_create : typing.Optional[typing.Sequence[CustomEnvironmentFeatureVersionFeatureState]]
            Array of feature states that will be created in the new version. Note: these can only include segment overrides.

        feature_states_to_update : typing.Optional[typing.Sequence[CustomEnvironmentFeatureVersionFeatureState]]
            Array of feature states to update in the new version.

        segment_ids_to_delete_overrides : typing.Optional[typing.Sequence[int]]
            List of segment ids for which the segment overrides will be removed in the new version.

        publish_immediately : typing.Optional[bool]
            Boolean to confirm whether the new version should be publish immediately or not.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EnvironmentFeatureVersionCreate]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/environments/{encode_path_param(environment_pk)}/features/{encode_path_param(feature_pk)}/versions/",
            method="POST",
            json={
                "created_at": created_at,
                "updated_at": updated_at,
                "published": published,
                "live_from": live_from,
                "uuid": uuid_,
                "is_live": is_live,
                "published_by": published_by,
                "created_by": created_by,
                "description": description,
                "feature_states_to_create": convert_and_respect_annotation_metadata(
                    object_=feature_states_to_create,
                    annotation=typing.Optional[typing.Sequence[CustomEnvironmentFeatureVersionFeatureState]],
                    direction="write",
                ),
                "feature_states_to_update": convert_and_respect_annotation_metadata(
                    object_=feature_states_to_update,
                    annotation=typing.Optional[typing.Sequence[CustomEnvironmentFeatureVersionFeatureState]],
                    direction="write",
                ),
                "segment_ids_to_delete_overrides": segment_ids_to_delete_overrides,
                "publish_immediately": publish_immediately,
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
                    EnvironmentFeatureVersionCreate,
                    parse_obj_as(
                        type_=EnvironmentFeatureVersionCreate,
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

    async def api_v1environments_features_versions_featurestates_list(
        self,
        environment_pk: int,
        feature_pk: int,
        environment_feature_version_pk: typing.Optional[str],
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[CustomEnvironmentFeatureVersionFeatureState]]:
        """
        Parameters
        ----------
        environment_pk : int

        feature_pk : int

        environment_feature_version_pk : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CustomEnvironmentFeatureVersionFeatureState]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/environments/{encode_path_param(environment_pk)}/features/{encode_path_param(feature_pk)}/versions/{encode_path_param(environment_feature_version_pk)}/featurestates/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomEnvironmentFeatureVersionFeatureState],
                    parse_obj_as(
                        type_=typing.List[CustomEnvironmentFeatureVersionFeatureState],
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

    async def api_v1environments_features_versions_featurestates_create(
        self,
        environment_pk: int,
        feature_pk: int,
        environment_feature_version_pk: typing.Optional[str],
        *,
        feature_state_value: FeatureStateValue,
        id: typing.Optional[int] = OMIT,
        feature: typing.Optional[int] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        feature_segment: typing.Optional[CustomCreateSegmentOverrideFeatureSegment] = OMIT,
        deleted_at: typing.Optional[dt.datetime] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        live_from: typing.Optional[dt.datetime] = OMIT,
        environment: typing.Optional[int] = OMIT,
        identity: typing.Optional[int] = OMIT,
        change_request: typing.Optional[int] = OMIT,
        multivariate_feature_state_values: typing.Optional[typing.Sequence[MultivariateFeatureStateValue]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CustomEnvironmentFeatureVersionFeatureState]:
        """
        Parameters
        ----------
        environment_pk : int

        feature_pk : int

        environment_feature_version_pk : typing.Optional[str]

        feature_state_value : FeatureStateValue

        id : typing.Optional[int]

        feature : typing.Optional[int]

        enabled : typing.Optional[bool]

        feature_segment : typing.Optional[CustomCreateSegmentOverrideFeatureSegment]

        deleted_at : typing.Optional[dt.datetime]

        uuid_ : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        live_from : typing.Optional[dt.datetime]

        environment : typing.Optional[int]

        identity : typing.Optional[int]

        change_request : typing.Optional[int]

        multivariate_feature_state_values : typing.Optional[typing.Sequence[MultivariateFeatureStateValue]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomEnvironmentFeatureVersionFeatureState]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/environments/{encode_path_param(environment_pk)}/features/{encode_path_param(feature_pk)}/versions/{encode_path_param(environment_feature_version_pk)}/featurestates/",
            method="POST",
            json={
                "id": id,
                "feature": feature,
                "enabled": enabled,
                "feature_state_value": convert_and_respect_annotation_metadata(
                    object_=feature_state_value, annotation=FeatureStateValue, direction="write"
                ),
                "feature_segment": convert_and_respect_annotation_metadata(
                    object_=feature_segment,
                    annotation=typing.Optional[CustomCreateSegmentOverrideFeatureSegment],
                    direction="write",
                ),
                "deleted_at": deleted_at,
                "uuid": uuid_,
                "created_at": created_at,
                "updated_at": updated_at,
                "live_from": live_from,
                "environment": environment,
                "identity": identity,
                "change_request": change_request,
                "multivariate_feature_state_values": convert_and_respect_annotation_metadata(
                    object_=multivariate_feature_state_values,
                    annotation=typing.Sequence[MultivariateFeatureStateValue],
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
                    CustomEnvironmentFeatureVersionFeatureState,
                    parse_obj_as(
                        type_=CustomEnvironmentFeatureVersionFeatureState,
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

    async def api_v1environments_features_versions_featurestates_update(
        self,
        environment_pk: int,
        feature_pk: int,
        environment_feature_version_pk: typing.Optional[str],
        id_: int,
        *,
        feature_state_value: FeatureStateValue,
        id: typing.Optional[int] = OMIT,
        feature: typing.Optional[int] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        feature_segment: typing.Optional[CustomCreateSegmentOverrideFeatureSegment] = OMIT,
        deleted_at: typing.Optional[dt.datetime] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        live_from: typing.Optional[dt.datetime] = OMIT,
        environment: typing.Optional[int] = OMIT,
        identity: typing.Optional[int] = OMIT,
        change_request: typing.Optional[int] = OMIT,
        multivariate_feature_state_values: typing.Optional[typing.Sequence[MultivariateFeatureStateValue]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CustomEnvironmentFeatureVersionFeatureState]:
        """
        Parameters
        ----------
        environment_pk : int

        feature_pk : int

        environment_feature_version_pk : typing.Optional[str]

        id_ : int
            A unique integer value identifying this feature state.

        feature_state_value : FeatureStateValue

        id : typing.Optional[int]

        feature : typing.Optional[int]

        enabled : typing.Optional[bool]

        feature_segment : typing.Optional[CustomCreateSegmentOverrideFeatureSegment]

        deleted_at : typing.Optional[dt.datetime]

        uuid_ : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        live_from : typing.Optional[dt.datetime]

        environment : typing.Optional[int]

        identity : typing.Optional[int]

        change_request : typing.Optional[int]

        multivariate_feature_state_values : typing.Optional[typing.Sequence[MultivariateFeatureStateValue]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomEnvironmentFeatureVersionFeatureState]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/environments/{encode_path_param(environment_pk)}/features/{encode_path_param(feature_pk)}/versions/{encode_path_param(environment_feature_version_pk)}/featurestates/{encode_path_param(id_)}/",
            method="PUT",
            json={
                "id": id,
                "feature": feature,
                "enabled": enabled,
                "feature_state_value": convert_and_respect_annotation_metadata(
                    object_=feature_state_value, annotation=FeatureStateValue, direction="write"
                ),
                "feature_segment": convert_and_respect_annotation_metadata(
                    object_=feature_segment,
                    annotation=typing.Optional[CustomCreateSegmentOverrideFeatureSegment],
                    direction="write",
                ),
                "deleted_at": deleted_at,
                "uuid": uuid_,
                "created_at": created_at,
                "updated_at": updated_at,
                "live_from": live_from,
                "environment": environment,
                "identity": identity,
                "change_request": change_request,
                "multivariate_feature_state_values": convert_and_respect_annotation_metadata(
                    object_=multivariate_feature_state_values,
                    annotation=typing.Sequence[MultivariateFeatureStateValue],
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
                    CustomEnvironmentFeatureVersionFeatureState,
                    parse_obj_as(
                        type_=CustomEnvironmentFeatureVersionFeatureState,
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

    async def api_v1organisations_list(
        self, *, page: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PaginatedOrganisationSerializerFullList]:
        """
        Parameters
        ----------
        page : typing.Optional[int]
            A page number within the paginated result set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedOrganisationSerializerFullList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/organisations/",
            method="GET",
            params={
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedOrganisationSerializerFullList,
                    parse_obj_as(
                        type_=PaginatedOrganisationSerializerFullList,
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

    async def api_v1organisations_groups_list(
        self,
        organisation_pk: int,
        *,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedListUserPermissionGroupList]:
        """
        Parameters
        ----------
        organisation_pk : int

        page : typing.Optional[int]
            A page number within the paginated result set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedListUserPermissionGroupList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/organisations/{encode_path_param(organisation_pk)}/groups/",
            method="GET",
            params={
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedListUserPermissionGroupList,
                    parse_obj_as(
                        type_=PaginatedListUserPermissionGroupList,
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

    async def api_v1organisations_invites_list(
        self,
        organisation_pk: int,
        *,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedInviteListList]:
        """
        Parameters
        ----------
        organisation_pk : int

        page : typing.Optional[int]
            A page number within the paginated result set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedInviteListList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/organisations/{encode_path_param(organisation_pk)}/invites/",
            method="GET",
            params={
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedInviteListList,
                    parse_obj_as(
                        type_=PaginatedInviteListList,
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

    async def api_v1organisations_invites_create(
        self,
        organisation_pk: int,
        *,
        email: str,
        id: typing.Optional[int] = OMIT,
        role: typing.Optional[RoleEnum] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        permission_groups: typing.Optional[typing.Sequence[typing.Optional[int]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Invite]:
        """
        Parameters
        ----------
        organisation_pk : int

        email : str

        id : typing.Optional[int]

        role : typing.Optional[RoleEnum]

        date_created : typing.Optional[dt.datetime]

        permission_groups : typing.Optional[typing.Sequence[typing.Optional[int]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Invite]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/organisations/{encode_path_param(organisation_pk)}/invites/",
            method="POST",
            json={
                "id": id,
                "email": email,
                "role": role,
                "date_created": date_created,
                "permission_groups": permission_groups,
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
                    Invite,
                    parse_obj_as(
                        type_=Invite,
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

    async def api_v1organisations_roles_list(
        self,
        organisation_pk: str,
        *,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedRoleList]:
        """
        Parameters
        ----------
        organisation_pk : str

        page : typing.Optional[int]
            A page number within the paginated result set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedRoleList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/organisations/{encode_path_param(organisation_pk)}/roles/",
            method="GET",
            params={
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedRoleList,
                    parse_obj_as(
                        type_=PaginatedRoleList,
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

    async def api_v1organisations_projects_retrieve(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OrganisationSerializerFull]:
        """
        Parameters
        ----------
        id : int
            A unique integer value identifying this organisation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrganisationSerializerFull]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/organisations/{encode_path_param(id)}/projects/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrganisationSerializerFull,
                    parse_obj_as(
                        type_=OrganisationSerializerFull,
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

    async def api_v1projects_retrieve(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProjectRetrieve]:
        """
        Parameters
        ----------
        id : int
            A unique integer value identifying this project.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProjectRetrieve]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(id)}/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProjectRetrieve,
                    parse_obj_as(
                        type_=ProjectRetrieve,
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

    async def api_v1projects_update(
        self,
        id_: int,
        *,
        name: str,
        id: typing.Optional[int] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        organisation: typing.Optional[int] = OMIT,
        hide_disabled_flags: typing.Optional[bool] = OMIT,
        enable_dynamo_db: typing.Optional[bool] = OMIT,
        migration_status: typing.Optional[str] = OMIT,
        use_edge_identities: typing.Optional[bool] = OMIT,
        prevent_flag_defaults: typing.Optional[bool] = OMIT,
        enable_realtime_updates: typing.Optional[bool] = OMIT,
        only_allow_lower_case_feature_names: typing.Optional[bool] = OMIT,
        feature_name_regex: typing.Optional[str] = OMIT,
        show_edge_identity_overrides_for_feature: typing.Optional[bool] = OMIT,
        stale_flags_limit_days: typing.Optional[int] = OMIT,
        edge_v2migration_status: typing.Optional[EdgeV2MigrationStatusEnum] = OMIT,
        minimum_change_request_approvals: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProjectUpdate]:
        """
        Parameters
        ----------
        id_ : int
            A unique integer value identifying this project.

        name : str

        id : typing.Optional[int]

        uuid_ : typing.Optional[str]

        organisation : typing.Optional[int]

        hide_disabled_flags : typing.Optional[bool]
            If true will exclude flags from SDK which are disabled

        enable_dynamo_db : typing.Optional[bool]
            If true will sync environment data with dynamodb and allow access to dynamodb identities

        migration_status : typing.Optional[str]
            Edge migration status of the project; can be one of: MIGRATION_SCHEDULED, MIGRATION_COMPLETED, MIGRATION_IN_PROGRESS, MIGRATION_NOT_STARTED, NOT_APPLICABLE

        use_edge_identities : typing.Optional[bool]

        prevent_flag_defaults : typing.Optional[bool]
            Prevent defaults from being set in all environments when creating a feature.

        enable_realtime_updates : typing.Optional[bool]
            Enable this to trigger a realtime(sse) event whenever the value of a flag changes

        only_allow_lower_case_feature_names : typing.Optional[bool]
            Used by UI to validate feature names

        feature_name_regex : typing.Optional[str]
            Used for validating feature names

        show_edge_identity_overrides_for_feature : typing.Optional[bool]

        stale_flags_limit_days : typing.Optional[int]
            Number of days without modification in any environment before a flag is considered stale.

        edge_v2migration_status : typing.Optional[EdgeV2MigrationStatusEnum]
            [Edge V2 migration] Project migration status. Set to `IN_PROGRESS` to trigger migration start.

            * `NOT_STARTED` - Not Started
            * `IN_PROGRESS` - In Progress
            * `COMPLETE` - Complete
            * `INCOMPLETE` - Incomplete (identity overrides skipped)

        minimum_change_request_approvals : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProjectUpdate]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(id_)}/",
            method="PUT",
            json={
                "id": id,
                "uuid": uuid_,
                "name": name,
                "organisation": organisation,
                "hide_disabled_flags": hide_disabled_flags,
                "enable_dynamo_db": enable_dynamo_db,
                "migration_status": migration_status,
                "use_edge_identities": use_edge_identities,
                "prevent_flag_defaults": prevent_flag_defaults,
                "enable_realtime_updates": enable_realtime_updates,
                "only_allow_lower_case_feature_names": only_allow_lower_case_feature_names,
                "feature_name_regex": feature_name_regex,
                "show_edge_identity_overrides_for_feature": show_edge_identity_overrides_for_feature,
                "stale_flags_limit_days": stale_flags_limit_days,
                "edge_v2_migration_status": edge_v2migration_status,
                "minimum_change_request_approvals": minimum_change_request_approvals,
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
                    ProjectUpdate,
                    parse_obj_as(
                        type_=ProjectUpdate,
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

    async def api_v1projects_environments_retrieve(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProjectList]:
        """
        Parameters
        ----------
        id : int
            A unique integer value identifying this project.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProjectList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(id)}/environments/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProjectList,
                    parse_obj_as(
                        type_=ProjectList,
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

    async def api_v1projects_change_requests_list(
        self,
        project_pk: str,
        *,
        committed: typing.Optional[bool] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        segment_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedProjectChangeRequestListList]:
        """
        Parameters
        ----------
        project_pk : str

        committed : typing.Optional[bool]
            Filter on the committed status of a change request.

        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        search : typing.Optional[str]
            Fuzzy search across Change Request titles.

        segment_id : typing.Optional[int]
            Filter change requests which match a specific segment id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedProjectChangeRequestListList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/change-requests/",
            method="GET",
            params={
                "committed": committed,
                "page": page,
                "page_size": page_size,
                "search": search,
                "segment_id": segment_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedProjectChangeRequestListList,
                    parse_obj_as(
                        type_=PaginatedProjectChangeRequestListList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        WorkflowsError,
                        parse_obj_as(
                            type_=WorkflowsError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def api_v1projects_feature_health_events_list(
        self, project_pk: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[FeatureHealthEvent]]:
        """
        Parameters
        ----------
        project_pk : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[FeatureHealthEvent]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/feature-health/events/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FeatureHealthEvent],
                    parse_obj_as(
                        type_=typing.List[FeatureHealthEvent],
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

    async def api_v1projects_features_list(
        self,
        project_pk: int,
        *,
        environment: typing.Optional[int] = None,
        group_owners: typing.Optional[str] = None,
        identity: typing.Optional[str] = None,
        is_archived: typing.Optional[bool] = None,
        is_enabled: typing.Optional[bool] = None,
        owners: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        segment: typing.Optional[int] = None,
        sort_direction: typing.Optional[ApiV1ProjectsFeaturesListRequestSortDirection] = None,
        sort_field: typing.Optional[ApiV1ProjectsFeaturesListRequestSortField] = None,
        tag_strategy: typing.Optional[ApiV1ProjectsFeaturesListRequestTagStrategy] = None,
        tags: typing.Optional[str] = None,
        value_search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedListFeatureList]:
        """
        Parameters
        ----------
        project_pk : int
            Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined

        environment : typing.Optional[int]
            Integer ID of the environment to view features in the context of.

        group_owners : typing.Optional[str]
            Comma separated list of group owner ids to filter on

        identity : typing.Optional[str]
            ID of the identity to sort features with identity overrides first.

        is_archived : typing.Optional[bool]

        is_enabled : typing.Optional[bool]
            Boolean value to filter features as enabled or disabled.

        owners : typing.Optional[str]
            Comma separated list of owner ids to filter on

        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        search : typing.Optional[str]

        segment : typing.Optional[int]
            Integer ID of the segment to retrieve segment overrides for.

        sort_direction : typing.Optional[ApiV1ProjectsFeaturesListRequestSortDirection]
            * `ASC` - ASC
            * `DESC` - DESC

        sort_field : typing.Optional[ApiV1ProjectsFeaturesListRequestSortField]
            * `created_date` - created_date
            * `name` - name

        tag_strategy : typing.Optional[ApiV1ProjectsFeaturesListRequestTagStrategy]
            * `UNION` - UNION
            * `INTERSECTION` - INTERSECTION

        tags : typing.Optional[str]
            Comma separated list of tag ids to filter on (AND with INTERSECTION, and OR with UNION via tag_strategy)

        value_search : typing.Optional[str]
            Value of type int, string, or boolean to filter features based on their values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedListFeatureList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/",
            method="GET",
            params={
                "environment": environment,
                "group_owners": group_owners,
                "identity": identity,
                "is_archived": is_archived,
                "is_enabled": is_enabled,
                "owners": owners,
                "page": page,
                "page_size": page_size,
                "search": search,
                "segment": segment,
                "sort_direction": sort_direction,
                "sort_field": sort_field,
                "tag_strategy": tag_strategy,
                "tags": tags,
                "value_search": value_search,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedListFeatureList,
                    parse_obj_as(
                        type_=PaginatedListFeatureList,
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

    async def api_v1projects_features_create(
        self,
        project_pk: int,
        *,
        name: str,
        id: typing.Optional[int] = OMIT,
        type: typing.Optional[TypeD77Enum] = OMIT,
        default_enabled: typing.Optional[bool] = OMIT,
        initial_value: typing.Optional[str] = OMIT,
        created_date: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[int]] = OMIT,
        multivariate_options: typing.Optional[typing.Sequence[NestedMultivariateFeatureOption]] = OMIT,
        is_archived: typing.Optional[bool] = OMIT,
        owners: typing.Optional[typing.Sequence[UserList]] = OMIT,
        group_owners: typing.Optional[typing.Sequence[UserPermissionGroupSummary]] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        project: typing.Optional[int] = OMIT,
        environment_feature_state: typing.Optional[FeatureStateSerializerSmall] = OMIT,
        segment_feature_state: typing.Optional[FeatureStateSerializerSmall] = OMIT,
        num_segment_overrides: typing.Optional[int] = OMIT,
        num_identity_overrides: typing.Optional[int] = OMIT,
        is_num_identity_overrides_complete: typing.Optional[bool] = OMIT,
        is_server_key_only: typing.Optional[bool] = OMIT,
        last_modified_in_any_environment: typing.Optional[dt.datetime] = OMIT,
        last_modified_in_current_environment: typing.Optional[dt.datetime] = OMIT,
        metadata: typing.Optional[typing.Sequence[Metadata]] = OMIT,
        code_references_counts: typing.Optional[typing.Sequence[FeatureFlagCodeReferencesRepositoryCount]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListFeature]:
        """
        Parameters
        ----------
        project_pk : int
            Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined

        name : str

        id : typing.Optional[int]

        type : typing.Optional[TypeD77Enum]

        default_enabled : typing.Optional[bool]

        initial_value : typing.Optional[str]

        created_date : typing.Optional[dt.datetime]

        description : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[int]]

        multivariate_options : typing.Optional[typing.Sequence[NestedMultivariateFeatureOption]]

        is_archived : typing.Optional[bool]

        owners : typing.Optional[typing.Sequence[UserList]]

        group_owners : typing.Optional[typing.Sequence[UserPermissionGroupSummary]]

        uuid_ : typing.Optional[str]

        project : typing.Optional[int]
            Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined

        environment_feature_state : typing.Optional[FeatureStateSerializerSmall]

        segment_feature_state : typing.Optional[FeatureStateSerializerSmall]

        num_segment_overrides : typing.Optional[int]
            Number of segment overrides that exist for the given feature in the environment provided by the `environment` query parameter.

        num_identity_overrides : typing.Optional[int]
            Number of identity overrides that exist for the given feature in the environment provided by the `environment` query parameter. Note: will return null for Edge enabled projects.

        is_num_identity_overrides_complete : typing.Optional[bool]

        is_server_key_only : typing.Optional[bool]

        last_modified_in_any_environment : typing.Optional[dt.datetime]
            Datetime representing the last time that the feature was modified in any environment in the given project. Note: requires feature versioning v2 enabled on the environment.

        last_modified_in_current_environment : typing.Optional[dt.datetime]
            Datetime representing the last time that the feature was modified in any environment in the current environment. Note: requires that the environment query parameter is passed and feature versioning v2 enabled on the environment.

        metadata : typing.Optional[typing.Sequence[Metadata]]

        code_references_counts : typing.Optional[typing.Sequence[FeatureFlagCodeReferencesRepositoryCount]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListFeature]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/",
            method="POST",
            json={
                "id": id,
                "name": name,
                "type": type,
                "default_enabled": default_enabled,
                "initial_value": initial_value,
                "created_date": created_date,
                "description": description,
                "tags": tags,
                "multivariate_options": convert_and_respect_annotation_metadata(
                    object_=multivariate_options,
                    annotation=typing.Sequence[NestedMultivariateFeatureOption],
                    direction="write",
                ),
                "is_archived": is_archived,
                "owners": convert_and_respect_annotation_metadata(
                    object_=owners, annotation=typing.Sequence[UserList], direction="write"
                ),
                "group_owners": convert_and_respect_annotation_metadata(
                    object_=group_owners, annotation=typing.Sequence[UserPermissionGroupSummary], direction="write"
                ),
                "uuid": uuid_,
                "project": project,
                "environment_feature_state": convert_and_respect_annotation_metadata(
                    object_=environment_feature_state,
                    annotation=typing.Optional[FeatureStateSerializerSmall],
                    direction="write",
                ),
                "segment_feature_state": convert_and_respect_annotation_metadata(
                    object_=segment_feature_state,
                    annotation=typing.Optional[FeatureStateSerializerSmall],
                    direction="write",
                ),
                "num_segment_overrides": num_segment_overrides,
                "num_identity_overrides": num_identity_overrides,
                "is_num_identity_overrides_complete": is_num_identity_overrides_complete,
                "is_server_key_only": is_server_key_only,
                "last_modified_in_any_environment": last_modified_in_any_environment,
                "last_modified_in_current_environment": last_modified_in_current_environment,
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=typing.Sequence[Metadata], direction="write"
                ),
                "code_references_counts": convert_and_respect_annotation_metadata(
                    object_=code_references_counts,
                    annotation=typing.Sequence[FeatureFlagCodeReferencesRepositoryCount],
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
                    ListFeature,
                    parse_obj_as(
                        type_=ListFeature,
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

    async def api_v1projects_features_code_references_retrieve(
        self, project_pk: int, feature_pk: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FeatureFlagCodeReferencesRepositorySummary]:
        """
        API view to retrieve code references for a specific feature in a project

        Parameters
        ----------
        project_pk : int

        feature_pk : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FeatureFlagCodeReferencesRepositorySummary]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/{encode_path_param(feature_pk)}/code-references/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeatureFlagCodeReferencesRepositorySummary,
                    parse_obj_as(
                        type_=FeatureFlagCodeReferencesRepositorySummary,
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

    async def api_v1projects_features_feature_external_resources_list(
        self,
        project_pk: str,
        feature_pk: int,
        *,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedFeatureExternalResourceList]:
        """
        Parameters
        ----------
        project_pk : str

        feature_pk : int

        page : typing.Optional[int]
            A page number within the paginated result set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedFeatureExternalResourceList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/{encode_path_param(feature_pk)}/feature-external-resources/",
            method="GET",
            params={
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedFeatureExternalResourceList,
                    parse_obj_as(
                        type_=PaginatedFeatureExternalResourceList,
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

    async def api_v1projects_features_mv_options_list(
        self,
        project_pk: str,
        feature_pk: int,
        *,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedMultivariateFeatureOptionList]:
        """
        Parameters
        ----------
        project_pk : str

        feature_pk : int

        page : typing.Optional[int]
            A page number within the paginated result set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedMultivariateFeatureOptionList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/{encode_path_param(feature_pk)}/mv-options/",
            method="GET",
            params={
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedMultivariateFeatureOptionList,
                    parse_obj_as(
                        type_=PaginatedMultivariateFeatureOptionList,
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

    async def api_v1projects_features_mv_options_create(
        self,
        project_pk: str,
        feature_pk: int,
        *,
        feature: int,
        id: typing.Optional[int] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        type: typing.Optional[MultivariateFeatureOptionType] = OMIT,
        integer_value: typing.Optional[int] = OMIT,
        string_value: typing.Optional[str] = OMIT,
        boolean_value: typing.Optional[bool] = OMIT,
        default_percentage_allocation: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MultivariateFeatureOption]:
        """
        Parameters
        ----------
        project_pk : str

        feature_pk : int

        feature : int

        id : typing.Optional[int]

        uuid_ : typing.Optional[str]

        type : typing.Optional[MultivariateFeatureOptionType]

        integer_value : typing.Optional[int]

        string_value : typing.Optional[str]

        boolean_value : typing.Optional[bool]

        default_percentage_allocation : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MultivariateFeatureOption]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/{encode_path_param(feature_pk)}/mv-options/",
            method="POST",
            json={
                "id": id,
                "uuid": uuid_,
                "type": convert_and_respect_annotation_metadata(
                    object_=type, annotation=MultivariateFeatureOptionType, direction="write"
                ),
                "integer_value": integer_value,
                "string_value": string_value,
                "boolean_value": boolean_value,
                "default_percentage_allocation": default_percentage_allocation,
                "feature": feature,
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
                    MultivariateFeatureOption,
                    parse_obj_as(
                        type_=MultivariateFeatureOption,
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

    async def api_v1projects_features_mv_options_update(
        self,
        project_pk: str,
        feature_pk: int,
        id_: int,
        *,
        feature: int,
        id: typing.Optional[int] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        type: typing.Optional[MultivariateFeatureOptionType] = OMIT,
        integer_value: typing.Optional[int] = OMIT,
        string_value: typing.Optional[str] = OMIT,
        boolean_value: typing.Optional[bool] = OMIT,
        default_percentage_allocation: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MultivariateFeatureOption]:
        """
        Parameters
        ----------
        project_pk : str

        feature_pk : int

        id_ : int
            A unique integer value identifying this multivariate feature option.

        feature : int

        id : typing.Optional[int]

        uuid_ : typing.Optional[str]

        type : typing.Optional[MultivariateFeatureOptionType]

        integer_value : typing.Optional[int]

        string_value : typing.Optional[str]

        boolean_value : typing.Optional[bool]

        default_percentage_allocation : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MultivariateFeatureOption]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/{encode_path_param(feature_pk)}/mv-options/{encode_path_param(id_)}/",
            method="PUT",
            json={
                "id": id,
                "uuid": uuid_,
                "type": convert_and_respect_annotation_metadata(
                    object_=type, annotation=MultivariateFeatureOptionType, direction="write"
                ),
                "integer_value": integer_value,
                "string_value": string_value,
                "boolean_value": boolean_value,
                "default_percentage_allocation": default_percentage_allocation,
                "feature": feature,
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
                    MultivariateFeatureOption,
                    parse_obj_as(
                        type_=MultivariateFeatureOption,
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

    async def api_v1projects_features_mv_options_destroy(
        self, project_pk: str, feature_pk: int, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        project_pk : str

        feature_pk : int

        id : int
            A unique integer value identifying this multivariate feature option.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/{encode_path_param(feature_pk)}/mv-options/{encode_path_param(id)}/",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def api_v1projects_features_retrieve(
        self, project_pk: int, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListFeature]:
        """
        Parameters
        ----------
        project_pk : int
            Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined

        id : int
            A unique integer value identifying this feature.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListFeature]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/{encode_path_param(id)}/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListFeature,
                    parse_obj_as(
                        type_=ListFeature,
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

    async def api_v1projects_features_update(
        self,
        project_pk: int,
        id_: int,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[TypeD77Enum] = OMIT,
        default_enabled: typing.Optional[bool] = OMIT,
        initial_value: typing.Optional[str] = OMIT,
        created_date: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[int]] = OMIT,
        multivariate_options: typing.Optional[typing.Sequence[NestedMultivariateFeatureOption]] = OMIT,
        is_archived: typing.Optional[bool] = OMIT,
        owners: typing.Optional[typing.Sequence[UserList]] = OMIT,
        group_owners: typing.Optional[typing.Sequence[UserPermissionGroupSummary]] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        project: typing.Optional[int] = OMIT,
        environment_feature_state: typing.Optional[FeatureStateSerializerSmall] = OMIT,
        segment_feature_state: typing.Optional[FeatureStateSerializerSmall] = OMIT,
        num_segment_overrides: typing.Optional[int] = OMIT,
        num_identity_overrides: typing.Optional[int] = OMIT,
        is_num_identity_overrides_complete: typing.Optional[bool] = OMIT,
        is_server_key_only: typing.Optional[bool] = OMIT,
        last_modified_in_any_environment: typing.Optional[dt.datetime] = OMIT,
        last_modified_in_current_environment: typing.Optional[dt.datetime] = OMIT,
        metadata: typing.Optional[typing.Sequence[Metadata]] = OMIT,
        code_references_counts: typing.Optional[typing.Sequence[FeatureFlagCodeReferencesRepositoryCount]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateFeature]:
        """
        Parameters
        ----------
        project_pk : int
            Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined

        id_ : int
            A unique integer value identifying this feature.

        id : typing.Optional[int]

        name : typing.Optional[str]

        type : typing.Optional[TypeD77Enum]

        default_enabled : typing.Optional[bool]

        initial_value : typing.Optional[str]

        created_date : typing.Optional[dt.datetime]

        description : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[int]]

        multivariate_options : typing.Optional[typing.Sequence[NestedMultivariateFeatureOption]]

        is_archived : typing.Optional[bool]

        owners : typing.Optional[typing.Sequence[UserList]]

        group_owners : typing.Optional[typing.Sequence[UserPermissionGroupSummary]]

        uuid_ : typing.Optional[str]

        project : typing.Optional[int]
            Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined

        environment_feature_state : typing.Optional[FeatureStateSerializerSmall]

        segment_feature_state : typing.Optional[FeatureStateSerializerSmall]

        num_segment_overrides : typing.Optional[int]
            Number of segment overrides that exist for the given feature in the environment provided by the `environment` query parameter.

        num_identity_overrides : typing.Optional[int]
            Number of identity overrides that exist for the given feature in the environment provided by the `environment` query parameter. Note: will return null for Edge enabled projects.

        is_num_identity_overrides_complete : typing.Optional[bool]

        is_server_key_only : typing.Optional[bool]

        last_modified_in_any_environment : typing.Optional[dt.datetime]
            Datetime representing the last time that the feature was modified in any environment in the given project. Note: requires feature versioning v2 enabled on the environment.

        last_modified_in_current_environment : typing.Optional[dt.datetime]
            Datetime representing the last time that the feature was modified in any environment in the current environment. Note: requires that the environment query parameter is passed and feature versioning v2 enabled on the environment.

        metadata : typing.Optional[typing.Sequence[Metadata]]

        code_references_counts : typing.Optional[typing.Sequence[FeatureFlagCodeReferencesRepositoryCount]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateFeature]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/{encode_path_param(id_)}/",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "type": type,
                "default_enabled": default_enabled,
                "initial_value": initial_value,
                "created_date": created_date,
                "description": description,
                "tags": tags,
                "multivariate_options": convert_and_respect_annotation_metadata(
                    object_=multivariate_options,
                    annotation=typing.Sequence[NestedMultivariateFeatureOption],
                    direction="write",
                ),
                "is_archived": is_archived,
                "owners": convert_and_respect_annotation_metadata(
                    object_=owners, annotation=typing.Sequence[UserList], direction="write"
                ),
                "group_owners": convert_and_respect_annotation_metadata(
                    object_=group_owners, annotation=typing.Sequence[UserPermissionGroupSummary], direction="write"
                ),
                "uuid": uuid_,
                "project": project,
                "environment_feature_state": convert_and_respect_annotation_metadata(
                    object_=environment_feature_state,
                    annotation=typing.Optional[FeatureStateSerializerSmall],
                    direction="write",
                ),
                "segment_feature_state": convert_and_respect_annotation_metadata(
                    object_=segment_feature_state,
                    annotation=typing.Optional[FeatureStateSerializerSmall],
                    direction="write",
                ),
                "num_segment_overrides": num_segment_overrides,
                "num_identity_overrides": num_identity_overrides,
                "is_num_identity_overrides_complete": is_num_identity_overrides_complete,
                "is_server_key_only": is_server_key_only,
                "last_modified_in_any_environment": last_modified_in_any_environment,
                "last_modified_in_current_environment": last_modified_in_current_environment,
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=typing.Sequence[Metadata], direction="write"
                ),
                "code_references_counts": convert_and_respect_annotation_metadata(
                    object_=code_references_counts,
                    annotation=typing.Sequence[FeatureFlagCodeReferencesRepositoryCount],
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
                    UpdateFeature,
                    parse_obj_as(
                        type_=UpdateFeature,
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

    async def api_v1projects_features_evaluation_data_retrieve(
        self,
        project_pk: int,
        id: int,
        *,
        environment_id: int,
        client_application_name: typing.Optional[str] = None,
        client_application_version: typing.Optional[str] = None,
        period: typing.Optional[int] = None,
        user_agent: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FeatureEvaluationData]:
        """
        Parameters
        ----------
        project_pk : int
            Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined

        id : int
            A unique integer value identifying this feature.

        environment_id : int

        client_application_name : typing.Optional[str]

        client_application_version : typing.Optional[str]

        period : typing.Optional[int]
            number of days

        user_agent : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FeatureEvaluationData]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/features/{encode_path_param(id)}/evaluation-data/",
            method="GET",
            params={
                "client_application_name": client_application_name,
                "client_application_version": client_application_version,
                "environment_id": environment_id,
                "period": period,
                "user_agent": user_agent,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeatureEvaluationData,
                    parse_obj_as(
                        type_=FeatureEvaluationData,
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

    async def api_v1projects_release_pipelines_list(
        self,
        project_pk: str,
        *,
        ordering: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedReleasePipelineList]:
        """
        Parameters
        ----------
        project_pk : str

        ordering : typing.Optional[str]
            Which field to use when ordering the results.

        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedReleasePipelineList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/release-pipelines/",
            method="GET",
            params={
                "ordering": ordering,
                "page": page,
                "page_size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedReleasePipelineList,
                    parse_obj_as(
                        type_=PaginatedReleasePipelineList,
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

    async def api_v1projects_release_pipelines_retrieve(
        self, project_pk: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ReleasePipelineDetail]:
        """
        Parameters
        ----------
        project_pk : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReleasePipelineDetail]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/release-pipelines/{encode_path_param(id)}/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReleasePipelineDetail,
                    parse_obj_as(
                        type_=ReleasePipelineDetail,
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

    async def api_v1projects_release_pipelines_add_feature_create(
        self,
        project_pk: str,
        id_: str,
        *,
        name: str,
        id: typing.Optional[int] = OMIT,
        project: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        stages_count: typing.Optional[int] = OMIT,
        published_at: typing.Optional[dt.datetime] = OMIT,
        published_by: typing.Optional[int] = OMIT,
        features: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ReleasePipeline]:
        """
        Parameters
        ----------
        project_pk : str

        id_ : str

        name : str

        id : typing.Optional[int]

        project : typing.Optional[int]

        description : typing.Optional[str]

        stages_count : typing.Optional[int]

        published_at : typing.Optional[dt.datetime]

        published_by : typing.Optional[int]

        features : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReleasePipeline]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/release-pipelines/{encode_path_param(id_)}/add-feature/",
            method="POST",
            json={
                "id": id,
                "name": name,
                "project": project,
                "description": description,
                "stages_count": stages_count,
                "published_at": published_at,
                "published_by": published_by,
                "features": features,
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
                    ReleasePipeline,
                    parse_obj_as(
                        type_=ReleasePipeline,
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

    async def api_v1projects_segments_list(
        self,
        project_pk: int,
        *,
        identity: typing.Optional[str] = None,
        include_feature_specific: typing.Optional[bool] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        q: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedSegmentList]:
        """
        Parameters
        ----------
        project_pk : int

        identity : typing.Optional[str]
            Optionally provide the id of an identity to get only the segments they match

        include_feature_specific : typing.Optional[bool]

        page : typing.Optional[int]
            A page number within the paginated result set.

        page_size : typing.Optional[int]
            Number of results to return per page.

        q : typing.Optional[str]
            Search term to find segment with given term in their name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedSegmentList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/segments/",
            method="GET",
            params={
                "identity": identity,
                "include_feature_specific": include_feature_specific,
                "page": page,
                "page_size": page_size,
                "q": q,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedSegmentList,
                    parse_obj_as(
                        type_=PaginatedSegmentList,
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

    async def api_v1projects_segments_create(
        self,
        project_pk: int,
        *,
        name: str,
        project: int,
        rules: typing.Sequence[SegmentRule],
        id: typing.Optional[int] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        feature: typing.Optional[int] = OMIT,
        version_of: typing.Optional[int] = OMIT,
        metadata: typing.Optional[typing.Sequence[Metadata]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Segment]:
        """
        Parameters
        ----------
        project_pk : int

        name : str

        project : int

        rules : typing.Sequence[SegmentRule]

        id : typing.Optional[int]

        uuid_ : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        description : typing.Optional[str]

        feature : typing.Optional[int]

        version_of : typing.Optional[int]

        metadata : typing.Optional[typing.Sequence[Metadata]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Segment]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/segments/",
            method="POST",
            json={
                "id": id,
                "uuid": uuid_,
                "created_at": created_at,
                "updated_at": updated_at,
                "name": name,
                "description": description,
                "project": project,
                "feature": feature,
                "version_of": version_of,
                "rules": convert_and_respect_annotation_metadata(
                    object_=rules, annotation=typing.Sequence[SegmentRule], direction="write"
                ),
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=typing.Sequence[Metadata], direction="write"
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
                    Segment,
                    parse_obj_as(
                        type_=Segment,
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

    async def api_v1projects_segments_retrieve(
        self, project_pk: int, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Segment]:
        """
        Parameters
        ----------
        project_pk : int

        id : int
            A unique integer value identifying this segment.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Segment]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/segments/{encode_path_param(id)}/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Segment,
                    parse_obj_as(
                        type_=Segment,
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

    async def api_v1projects_segments_update(
        self,
        project_pk: int,
        id_: int,
        *,
        name: str,
        project: int,
        rules: typing.Sequence[SegmentRule],
        id: typing.Optional[int] = OMIT,
        uuid_: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        feature: typing.Optional[int] = OMIT,
        version_of: typing.Optional[int] = OMIT,
        metadata: typing.Optional[typing.Sequence[Metadata]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Segment]:
        """
        Parameters
        ----------
        project_pk : int

        id_ : int
            A unique integer value identifying this segment.

        name : str

        project : int

        rules : typing.Sequence[SegmentRule]

        id : typing.Optional[int]

        uuid_ : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        description : typing.Optional[str]

        feature : typing.Optional[int]

        version_of : typing.Optional[int]

        metadata : typing.Optional[typing.Sequence[Metadata]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Segment]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/projects/{encode_path_param(project_pk)}/segments/{encode_path_param(id_)}/",
            method="PUT",
            json={
                "id": id,
                "uuid": uuid_,
                "created_at": created_at,
                "updated_at": updated_at,
                "name": name,
                "description": description,
                "project": project,
                "feature": feature,
                "version_of": version_of,
                "rules": convert_and_respect_annotation_metadata(
                    object_=rules, annotation=typing.Sequence[SegmentRule], direction="write"
                ),
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=typing.Sequence[Metadata], direction="write"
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
                    Segment,
                    parse_obj_as(
                        type_=Segment,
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
