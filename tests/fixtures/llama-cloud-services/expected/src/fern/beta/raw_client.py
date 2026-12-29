

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.agent_data import AgentData
from ..types.batch_file_status import BatchFileStatus
from ..types.batch_item_list_response import BatchItemListResponse
from ..types.batch_job_cancel_response import BatchJobCancelResponse
from ..types.batch_job_query_response import BatchJobQueryResponse
from ..types.batch_job_response import BatchJobResponse
from ..types.batch_job_status import BatchJobStatus
from ..types.batch_job_status_response import BatchJobStatusResponse
from ..types.batch_job_type import BatchJobType
from ..types.delete_response import DeleteResponse
from ..types.directory_file_query_response import DirectoryFileQueryResponse
from ..types.directory_file_response import DirectoryFileResponse
from ..types.directory_query_response import DirectoryQueryResponse
from ..types.directory_response import DirectoryResponse
from ..types.directory_sync_job_response import DirectorySyncJobResponse
from ..types.file import File
from ..types.file_create_permission_info_value import FileCreatePermissionInfoValue
from ..types.file_create_resource_info_value import FileCreateResourceInfoValue
from ..types.file_filter import FileFilter
from ..types.file_query_response import FileQueryResponse
from ..types.filter_operation import FilterOperation
from ..types.http_validation_error import HttpValidationError
from ..types.item_processing_results_response import ItemProcessingResultsResponse
from ..types.llama_parse_parameters import LlamaParseParameters
from ..types.paginated_response_agent_data import PaginatedResponseAgentData
from ..types.paginated_response_aggregate_group import PaginatedResponseAggregateGroup
from ..types.paginated_response_spreadsheet_job import PaginatedResponseSpreadsheetJob
from ..types.parse_configuration import ParseConfiguration
from ..types.parse_configuration_query_response import ParseConfigurationQueryResponse
from ..types.presigned_url import PresignedUrl
from ..types.split_category import SplitCategory
from ..types.split_document_input import SplitDocumentInput
from ..types.split_job_query_response import SplitJobQueryResponse
from ..types.split_job_response import SplitJobResponse
from ..types.split_strategy import SplitStrategy
from ..types.spreadsheet_job import SpreadsheetJob
from ..types.spreadsheet_parsing_config import SpreadsheetParsingConfig
from ..types.spreadsheet_result_type import SpreadsheetResultType
from ..types.usage_metric_query_response import UsageMetricQueryResponse
from .types.batch_job_create_request_job_config import BatchJobCreateRequestJobConfig
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawBetaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_usage_metrics(
        self,
        *,
        organization_id: str,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        include_total: typing.Optional[bool] = None,
        project_id: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        event_types: typing.Optional[typing.Sequence[str]] = None,
        days: typing.Optional[typing.Sequence[str]] = None,
        day_on_or_before: typing.Optional[str] = None,
        day_on_or_after: typing.Optional[str] = None,
        event_aggregation_type: typing.Optional[str] = None,
        event_aggregation_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UsageMetricQueryResponse]:
        """
        List usage metrics with filtering and pagination.

        Parameters
        ----------
        organization_id : str

        page_size : typing.Optional[int]
            Number of items per page

        page_token : typing.Optional[str]
            Token for pagination

        include_total : typing.Optional[bool]
            Include total count in response

        project_id : typing.Optional[str]
            Filter by project ID

        user_id : typing.Optional[str]
            Filter by user ID

        event_types : typing.Optional[typing.Sequence[str]]
            Filter by event types

        days : typing.Optional[typing.Sequence[str]]
            Filter by specific days (YYYY-MM-DD)

        day_on_or_before : typing.Optional[str]
            Filter by days on or before this date (YYYY-MM-DD)

        day_on_or_after : typing.Optional[str]
            Filter by days on or after this date (YYYY-MM-DD)

        event_aggregation_type : typing.Optional[str]
            Filter by event aggregation type

        event_aggregation_key : typing.Optional[str]
            Filter by event aggregation key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UsageMetricQueryResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/usage-metrics",
            method="GET",
            params={
                "page_size": page_size,
                "page_token": page_token,
                "include_total": include_total,
                "project_id": project_id,
                "user_id": user_id,
                "event_types": event_types,
                "days": days,
                "day_on_or_before": day_on_or_before,
                "day_on_or_after": day_on_or_after,
                "event_aggregation_type": event_aggregation_type,
                "event_aggregation_key": event_aggregation_key,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageMetricQueryResponse,
                    parse_obj_as(
                        type_=UsageMetricQueryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def get_agent_data(
        self,
        item_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentData]:
        """
        Get agent data by ID.

        Parameters
        ----------
        item_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AgentData]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/agent-data/{encode_path_param(item_id)}",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AgentData,
                    parse_obj_as(
                        type_=AgentData,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def update_agent_data(
        self,
        item_id: str,
        *,
        data: typing.Dict[str, typing.Any],
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentData]:
        """
        Update agent data by ID (overwrites).

        Parameters
        ----------
        item_id : str

        data : typing.Dict[str, typing.Any]

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AgentData]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/agent-data/{encode_path_param(item_id)}",
            method="PUT",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "data": data,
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
                    AgentData,
                    parse_obj_as(
                        type_=AgentData,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def delete_agent_data(
        self,
        item_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, str]]:
        """
        Delete agent data by ID.

        Parameters
        ----------
        item_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, str]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/agent-data/{encode_path_param(item_id)}",
            method="DELETE",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, str],
                    parse_obj_as(
                        type_=typing.Dict[str, str],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def create_agent_data(
        self,
        *,
        deployment_name: str,
        data: typing.Dict[str, typing.Any],
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        collection: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AgentData]:
        """
        Create new agent data.

        Parameters
        ----------
        deployment_name : str

        data : typing.Dict[str, typing.Any]

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        collection : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AgentData]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/agent-data",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "deployment_name": deployment_name,
                "collection": collection,
                "data": data,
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
                    AgentData,
                    parse_obj_as(
                        type_=AgentData,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def search_agent_data_api_v1beta_agent_data_search_post(
        self,
        *,
        deployment_name: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        page_size: typing.Optional[int] = OMIT,
        page_token: typing.Optional[str] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]] = OMIT,
        order_by: typing.Optional[str] = OMIT,
        collection: typing.Optional[str] = OMIT,
        include_total: typing.Optional[bool] = OMIT,
        offset: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedResponseAgentData]:
        """
        Search agent data with filtering, sorting, and pagination.

        Parameters
        ----------
        deployment_name : str
            The agent deployment's name to search within

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        page_size : typing.Optional[int]
            The maximum number of items to return. The service may return fewer than this value. If unspecified, a default page size will be used. The maximum value is typically 1000; values above this will be coerced to the maximum.

        page_token : typing.Optional[str]
            A page token, received from a previous list call. Provide this to retrieve the subsequent page.

        filter : typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]]
            A filter object or expression that filters resources listed in the response.

        order_by : typing.Optional[str]
            A comma-separated list of fields to order by, sorted in ascending order. Use 'field_name desc' to specify descending order.

        collection : typing.Optional[str]
            The logical agent data collection to search within

        include_total : typing.Optional[bool]
            Whether to include the total number of items in the response

        offset : typing.Optional[int]
            The offset to start from. If not provided, the first page is returned

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedResponseAgentData]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/agent-data/:search",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "page_size": page_size,
                "page_token": page_token,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter,
                    annotation=typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]],
                    direction="write",
                ),
                "order_by": order_by,
                "deployment_name": deployment_name,
                "collection": collection,
                "include_total": include_total,
                "offset": offset,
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
                    PaginatedResponseAgentData,
                    parse_obj_as(
                        type_=PaginatedResponseAgentData,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def aggregate_agent_data_api_v1beta_agent_data_aggregate_post(
        self,
        *,
        deployment_name: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        page_size: typing.Optional[int] = OMIT,
        page_token: typing.Optional[str] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]] = OMIT,
        order_by: typing.Optional[str] = OMIT,
        collection: typing.Optional[str] = OMIT,
        group_by: typing.Optional[typing.Sequence[str]] = OMIT,
        count: typing.Optional[bool] = OMIT,
        first: typing.Optional[bool] = OMIT,
        offset: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedResponseAggregateGroup]:
        """
        Aggregate agent data with grouping and optional counting/first item retrieval.

        Parameters
        ----------
        deployment_name : str
            The agent deployment's name to aggregate data for

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        page_size : typing.Optional[int]
            The maximum number of items to return. The service may return fewer than this value. If unspecified, a default page size will be used. The maximum value is typically 1000; values above this will be coerced to the maximum.

        page_token : typing.Optional[str]
            A page token, received from a previous list call. Provide this to retrieve the subsequent page.

        filter : typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]]
            A filter object or expression that filters resources listed in the response.

        order_by : typing.Optional[str]
            A comma-separated list of fields to order by, sorted in ascending order. Use 'field_name desc' to specify descending order.

        collection : typing.Optional[str]
            The logical agent data collection to aggregate data for

        group_by : typing.Optional[typing.Sequence[str]]
            The fields to group by. If empty, the entire dataset is grouped on. e.g. if left out, can be used for simple count operations

        count : typing.Optional[bool]
            Whether to count the number of items in each group

        first : typing.Optional[bool]
            Whether to return the first item in each group (Sorted by created_at)

        offset : typing.Optional[int]
            The offset to start from. If not provided, the first page is returned

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedResponseAggregateGroup]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/agent-data/:aggregate",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "page_size": page_size,
                "page_token": page_token,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter,
                    annotation=typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]],
                    direction="write",
                ),
                "order_by": order_by,
                "deployment_name": deployment_name,
                "collection": collection,
                "group_by": group_by,
                "count": count,
                "first": first,
                "offset": offset,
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
                    PaginatedResponseAggregateGroup,
                    parse_obj_as(
                        type_=PaginatedResponseAggregateGroup,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def delete_agent_data_by_query_api_v1beta_agent_data_delete_post(
        self,
        *,
        deployment_name: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        collection: typing.Optional[str] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DeleteResponse]:
        """
        Bulk delete agent data by query (deployment_name, collection, optional filters).

        Parameters
        ----------
        deployment_name : str
            The agent deployment's name to delete data for

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        collection : typing.Optional[str]
            The logical agent data collection to delete from

        filter : typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]]
            Optional filters to select which items to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/agent-data/:delete",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "deployment_name": deployment_name,
                "collection": collection,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter,
                    annotation=typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]],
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
                    DeleteResponse,
                    parse_obj_as(
                        type_=DeleteResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def create_file(
        self,
        *,
        name: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        external_file_id: typing.Optional[str] = OMIT,
        file_size: typing.Optional[int] = OMIT,
        last_modified_at: typing.Optional[dt.datetime] = OMIT,
        resource_info: typing.Optional[typing.Dict[str, typing.Optional[FileCreateResourceInfoValue]]] = OMIT,
        permission_info: typing.Optional[typing.Dict[str, typing.Optional[FileCreatePermissionInfoValue]]] = OMIT,
        data_source_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[File]:
        """
        Create a new file in the project.

        Args:
            file_create: File creation data
            project: Validated project from dependency
            db: Database session

        Returns:
            The created file

        Parameters
        ----------
        name : str
            Name that will be used for created file. If possible, always include the file extension in the name.

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        external_file_id : typing.Optional[str]
            The ID of the file in the external system

        file_size : typing.Optional[int]
            Size of the file in bytes

        last_modified_at : typing.Optional[dt.datetime]
            The last modified time of the file

        resource_info : typing.Optional[typing.Dict[str, typing.Optional[FileCreateResourceInfoValue]]]
            Resource information for the file

        permission_info : typing.Optional[typing.Dict[str, typing.Optional[FileCreatePermissionInfoValue]]]
            Permission information for the file

        data_source_id : typing.Optional[str]
            The ID of the data source that the file belongs to

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[File]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/files",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "name": name,
                "external_file_id": external_file_id,
                "file_size": file_size,
                "last_modified_at": last_modified_at,
                "resource_info": convert_and_respect_annotation_metadata(
                    object_=resource_info,
                    annotation=typing.Optional[typing.Dict[str, typing.Optional[FileCreateResourceInfoValue]]],
                    direction="write",
                ),
                "permission_info": convert_and_respect_annotation_metadata(
                    object_=permission_info,
                    annotation=typing.Optional[typing.Dict[str, typing.Optional[FileCreatePermissionInfoValue]]],
                    direction="write",
                ),
                "data_source_id": data_source_id,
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
                    File,
                    parse_obj_as(
                        type_=File,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def upsert_file(
        self,
        *,
        name: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        external_file_id: typing.Optional[str] = OMIT,
        file_size: typing.Optional[int] = OMIT,
        last_modified_at: typing.Optional[dt.datetime] = OMIT,
        resource_info: typing.Optional[typing.Dict[str, typing.Optional[FileCreateResourceInfoValue]]] = OMIT,
        permission_info: typing.Optional[typing.Dict[str, typing.Optional[FileCreatePermissionInfoValue]]] = OMIT,
        data_source_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[File]:
        """
        Upsert a file (create or update if exists) in the project.

        Args:
            file_create: File creation/update data
            project: Validated project from dependency
            db: Database session

        Returns:
            The upserted file

        Parameters
        ----------
        name : str
            Name that will be used for created file. If possible, always include the file extension in the name.

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        external_file_id : typing.Optional[str]
            The ID of the file in the external system

        file_size : typing.Optional[int]
            Size of the file in bytes

        last_modified_at : typing.Optional[dt.datetime]
            The last modified time of the file

        resource_info : typing.Optional[typing.Dict[str, typing.Optional[FileCreateResourceInfoValue]]]
            Resource information for the file

        permission_info : typing.Optional[typing.Dict[str, typing.Optional[FileCreatePermissionInfoValue]]]
            Permission information for the file

        data_source_id : typing.Optional[str]
            The ID of the data source that the file belongs to

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[File]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/files",
            method="PUT",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "name": name,
                "external_file_id": external_file_id,
                "file_size": file_size,
                "last_modified_at": last_modified_at,
                "resource_info": convert_and_respect_annotation_metadata(
                    object_=resource_info,
                    annotation=typing.Optional[typing.Dict[str, typing.Optional[FileCreateResourceInfoValue]]],
                    direction="write",
                ),
                "permission_info": convert_and_respect_annotation_metadata(
                    object_=permission_info,
                    annotation=typing.Optional[typing.Dict[str, typing.Optional[FileCreatePermissionInfoValue]]],
                    direction="write",
                ),
                "data_source_id": data_source_id,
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
                    File,
                    parse_obj_as(
                        type_=File,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def query_files(
        self,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        page_size: typing.Optional[int] = OMIT,
        page_token: typing.Optional[str] = OMIT,
        filter: typing.Optional[FileFilter] = OMIT,
        order_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FileQueryResponse]:
        """
        Query files with flexible filtering and pagination.

        Args:
            request: The query request with filters and pagination
            project: Validated project from dependency
            db: Database session

        Returns:
            Paginated response with files

        Parameters
        ----------
        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        page_size : typing.Optional[int]
            The maximum number of items to return. The service may return fewer than this value. If unspecified, a default page size will be used. The maximum value is typically 1000; values above this will be coerced to the maximum.

        page_token : typing.Optional[str]
            A page token, received from a previous list call. Provide this to retrieve the subsequent page.

        filter : typing.Optional[FileFilter]
            A filter object or expression that filters resources listed in the response.

        order_by : typing.Optional[str]
            A comma-separated list of fields to order by, sorted in ascending order. Use 'field_name desc' to specify descending order.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FileQueryResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/files/query",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "page_size": page_size,
                "page_token": page_token,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=typing.Optional[FileFilter], direction="write"
                ),
                "order_by": order_by,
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
                    FileQueryResponse,
                    parse_obj_as(
                        type_=FileQueryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def delete_file(
        self,
        file_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Delete a single file from the project.

        Args:
            file_id: The ID of the file to delete
            project: Validated project from dependency
            db: Database session

        Returns:
            None (204 No Content on success)

        Parameters
        ----------
        file_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/files/{encode_path_param(file_id)}",
            method="DELETE",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def list_parse_configurations(
        self,
        *,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        creator: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ParseConfigurationQueryResponse]:
        """
        List parse configurations for the current project.

        Args:
            project: Validated project from dependency
            user: Current user
            db: Database session
            page_size: Number of items per page
            page_token: Token for pagination
            name: Filter by configuration name
            creator: Filter by creator
            version: Filter by version

        Returns:
            Paginated response with parse configurations

        Parameters
        ----------
        page_size : typing.Optional[int]

        page_token : typing.Optional[str]

        name : typing.Optional[str]

        creator : typing.Optional[str]

        version : typing.Optional[str]

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ParseConfigurationQueryResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/parse-configurations",
            method="GET",
            params={
                "page_size": page_size,
                "page_token": page_token,
                "name": name,
                "creator": creator,
                "version": version,
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ParseConfigurationQueryResponse,
                    parse_obj_as(
                        type_=ParseConfigurationQueryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def create_parse_configuration(
        self,
        *,
        name: str,
        version: str,
        parameters: LlamaParseParameters,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        source_type: typing.Optional[str] = OMIT,
        source_id: typing.Optional[str] = OMIT,
        creator: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ParseConfiguration]:
        """
        Create a new parse configuration.

        Args:
            config_create: Parse configuration creation data
            project: Validated project from dependency
            user: Current user
            db: Database session

        Returns:
            The created parse configuration

        Parameters
        ----------
        name : str
            Name of the parse configuration

        version : str
            Version of the configuration

        parameters : LlamaParseParameters
            LlamaParseParameters configuration

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        source_type : typing.Optional[str]
            Type of the source (e.g., 'project')

        source_id : typing.Optional[str]
            ID of the source

        creator : typing.Optional[str]
            Creator of the configuration

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ParseConfiguration]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/parse-configurations",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "name": name,
                "source_type": source_type,
                "source_id": source_id,
                "creator": creator,
                "version": version,
                "parameters": convert_and_respect_annotation_metadata(
                    object_=parameters, annotation=LlamaParseParameters, direction="write"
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
                    ParseConfiguration,
                    parse_obj_as(
                        type_=ParseConfiguration,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def get_parse_configuration(
        self,
        config_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ParseConfiguration]:
        """
        Get a parse configuration by ID.

        Args:
            config_id: The ID of the parse configuration
            project: Validated project from dependency
            user: Current user
            db: Database session

        Returns:
            The parse configuration

        Parameters
        ----------
        config_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ParseConfiguration]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/parse-configurations/{encode_path_param(config_id)}",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ParseConfiguration,
                    parse_obj_as(
                        type_=ParseConfiguration,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def update_parse_configuration(
        self,
        config_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        parameters: typing.Optional[LlamaParseParameters] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ParseConfiguration]:
        """
        Update a parse configuration.

        Args:
            config_id: The ID of the parse configuration to update
            config_update: Update data
            project: Validated project from dependency
            user: Current user
            db: Database session

        Returns:
            The updated parse configuration

        Parameters
        ----------
        config_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        parameters : typing.Optional[LlamaParseParameters]
            Updated LlamaParseParameters configuration

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ParseConfiguration]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/parse-configurations/{encode_path_param(config_id)}",
            method="PUT",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "parameters": convert_and_respect_annotation_metadata(
                    object_=parameters, annotation=typing.Optional[LlamaParseParameters], direction="write"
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
                    ParseConfiguration,
                    parse_obj_as(
                        type_=ParseConfiguration,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def delete_parse_configuration(
        self,
        config_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Delete a parse configuration.

        Args:
            config_id: The ID of the parse configuration to delete
            project: Validated project from dependency
            user: Current user
            db: Database session

        Parameters
        ----------
        config_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/parse-configurations/{encode_path_param(config_id)}",
            method="DELETE",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def list_spreadsheet_jobs(
        self,
        *,
        include_results: typing.Optional[bool] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedResponseSpreadsheetJob]:
        """
        List spreadsheet parsing jobs.
        Experimental: This endpoint is not yet ready for production use and is subject to change at any time.

        Parameters
        ----------
        include_results : typing.Optional[bool]

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        page_size : typing.Optional[int]

        page_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedResponseSpreadsheetJob]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/sheets/jobs",
            method="GET",
            params={
                "include_results": include_results,
                "project_id": project_id,
                "organization_id": organization_id,
                "page_size": page_size,
                "page_token": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedResponseSpreadsheetJob,
                    parse_obj_as(
                        type_=PaginatedResponseSpreadsheetJob,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def create_spreadsheet_job(
        self,
        *,
        file_id: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        config: typing.Optional[SpreadsheetParsingConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SpreadsheetJob]:
        """
        Create a spreadsheet parsing job.
        Experimental: This endpoint is not yet ready for production use and is subject to change at any time.

        Parameters
        ----------
        file_id : str
            The ID of the file to parse

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        config : typing.Optional[SpreadsheetParsingConfig]
            Configuration for the parsing job

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SpreadsheetJob]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/sheets/jobs",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "file_id": file_id,
                "config": convert_and_respect_annotation_metadata(
                    object_=config, annotation=SpreadsheetParsingConfig, direction="write"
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
                    SpreadsheetJob,
                    parse_obj_as(
                        type_=SpreadsheetJob,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def get_spreadsheet_job(
        self,
        spreadsheet_job_id: str,
        *,
        include_results: typing.Optional[bool] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SpreadsheetJob]:
        """
        Get a spreadsheet parsing job.

        When include_results=True (default), the response will include extracted regions and results
        if the job is complete, eliminating the need for a separate /results call.

        Experimental: This endpoint is not yet ready for production use and is subject to change at any time.

        Parameters
        ----------
        spreadsheet_job_id : str

        include_results : typing.Optional[bool]

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SpreadsheetJob]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/sheets/jobs/{encode_path_param(spreadsheet_job_id)}",
            method="GET",
            params={
                "include_results": include_results,
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SpreadsheetJob,
                    parse_obj_as(
                        type_=SpreadsheetJob,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def delete_spreadsheet_job(
        self,
        spreadsheet_job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Any]:
        """
        Delete a spreadsheet parsing job and its associated data.
        Experimental: This endpoint is not yet ready for production use and is subject to change at any time.

        Parameters
        ----------
        spreadsheet_job_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/sheets/jobs/{encode_path_param(spreadsheet_job_id)}",
            method="DELETE",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def get_result_region(
        self,
        spreadsheet_job_id: str,
        region_id: str,
        region_type: SpreadsheetResultType,
        *,
        expires_at_seconds: typing.Optional[int] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PresignedUrl]:
        """
        Generate a presigned URL to download a specific extracted region.
        Experimental: This endpoint is not yet ready for production use and is subject to change at any time.

        Parameters
        ----------
        spreadsheet_job_id : str

        region_id : str

        region_type : SpreadsheetResultType

        expires_at_seconds : typing.Optional[int]

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PresignedUrl]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/sheets/jobs/{encode_path_param(spreadsheet_job_id)}/regions/{encode_path_param(region_id)}/result/{encode_path_param(region_type)}",
            method="GET",
            params={
                "expires_at_seconds": expires_at_seconds,
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PresignedUrl,
                    parse_obj_as(
                        type_=PresignedUrl,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def list_directories(
        self,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        data_source_id: typing.Optional[str] = None,
        include_deleted: typing.Optional[bool] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DirectoryQueryResponse]:
        """
        Parameters
        ----------
        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        name : typing.Optional[str]

        data_source_id : typing.Optional[str]

        include_deleted : typing.Optional[bool]

        page_size : typing.Optional[int]

        page_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DirectoryQueryResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/directories",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
                "name": name,
                "data_source_id": data_source_id,
                "include_deleted": include_deleted,
                "page_size": page_size,
                "page_token": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DirectoryQueryResponse,
                    parse_obj_as(
                        type_=DirectoryQueryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def create_directory(
        self,
        *,
        name: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        description: typing.Optional[str] = OMIT,
        data_source_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DirectoryResponse]:
        """
        Create a new directory within the specified project.

        If data_source_id is provided, validates that the data source exists
        and belongs to the same project.

        Parameters
        ----------
        name : str
            Human-readable name for the directory.

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        description : typing.Optional[str]
            Optional description shown to users.

        data_source_id : typing.Optional[str]
            Optional data source id the directory syncs from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DirectoryResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/directories",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "name": name,
                "description": description,
                "data_source_id": data_source_id,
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
                    DirectoryResponse,
                    parse_obj_as(
                        type_=DirectoryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def get_directory(
        self,
        directory_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DirectoryResponse]:
        """
        Retrieve a directory by its identifier.

        Parameters
        ----------
        directory_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DirectoryResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directories/{encode_path_param(directory_id)}",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DirectoryResponse,
                    parse_obj_as(
                        type_=DirectoryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def delete_directory(
        self,
        directory_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Permanently delete a directory.

        Parameters
        ----------
        directory_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directories/{encode_path_param(directory_id)}",
            method="DELETE",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def update_directory(
        self,
        directory_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DirectoryResponse]:
        """
        Update directory metadata.

        Parameters
        ----------
        directory_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        name : typing.Optional[str]
            Updated name for the directory.

        description : typing.Optional[str]
            Updated description for the directory.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DirectoryResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directories/{encode_path_param(directory_id)}",
            method="PATCH",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "name": name,
                "description": description,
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
                    DirectoryResponse,
                    parse_obj_as(
                        type_=DirectoryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def create_directory_sync_job(
        self,
        *,
        directory_id: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DirectorySyncJobResponse]:
        """
        Create a new directory sync job.

        Parameters
        ----------
        directory_id : str
            Directory being processed

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DirectorySyncJobResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/directory-sync-jobs/",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "directory_id": directory_id,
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
                    DirectorySyncJobResponse,
                    parse_obj_as(
                        type_=DirectorySyncJobResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def get_directory_sync_job(
        self,
        job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DirectorySyncJobResponse]:
        """
        Get a directory sync job by ID.

        Parameters
        ----------
        job_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DirectorySyncJobResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directory-sync-jobs/{encode_path_param(job_id)}",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DirectorySyncJobResponse,
                    parse_obj_as(
                        type_=DirectorySyncJobResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def list_directory_files(
        self,
        directory_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        display_name: typing.Optional[str] = None,
        display_name_contains: typing.Optional[str] = None,
        unique_id: typing.Optional[str] = None,
        file_id: typing.Optional[str] = None,
        include_deleted: typing.Optional[bool] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DirectoryFileQueryResponse]:
        """
        List all files within the specified directory with optional filtering and pagination.

        Parameters
        ----------
        directory_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        display_name : typing.Optional[str]

        display_name_contains : typing.Optional[str]

        unique_id : typing.Optional[str]

        file_id : typing.Optional[str]

        include_deleted : typing.Optional[bool]

        page_size : typing.Optional[int]

        page_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DirectoryFileQueryResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directories/{encode_path_param(directory_id)}/files",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
                "display_name": display_name,
                "display_name_contains": display_name_contains,
                "unique_id": unique_id,
                "file_id": file_id,
                "include_deleted": include_deleted,
                "page_size": page_size,
                "page_token": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DirectoryFileQueryResponse,
                    parse_obj_as(
                        type_=DirectoryFileQueryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def add_directory_file(
        self,
        directory_id: str,
        *,
        file_id: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        unique_id: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DirectoryFileResponse]:
        """
        Create a new file within the specified directory.

        The directory must exist and belong to the project passed in.
        The file_id must be provided and exist in the project.

        Parameters
        ----------
        directory_id : str

        file_id : str
            File ID for the storage location (required).

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        unique_id : typing.Optional[str]
            Unique identifier for the file in the directory. If not provided, will use the file's external_file_id or name.

        display_name : typing.Optional[str]
            Display name for the file. If not provided, will use the file's name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DirectoryFileResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directories/{encode_path_param(directory_id)}/files",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "file_id": file_id,
                "unique_id": unique_id,
                "display_name": display_name,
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
                    DirectoryFileResponse,
                    parse_obj_as(
                        type_=DirectoryFileResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def upload_file_to_directory(
        self,
        directory_id: str,
        *,
        upload_file: core.File,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        unique_id: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        external_file_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DirectoryFileResponse]:
        """
        Upload a file directly to a directory.

        Uploads a file and creates a directory file entry in a single operation.
        If unique_id or display_name are not provided, they will be derived from the file metadata.

        Parameters
        ----------
        directory_id : str

        upload_file : core.File
            See core.File for more documentation

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        unique_id : typing.Optional[str]

        display_name : typing.Optional[str]

        external_file_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DirectoryFileResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directories/{encode_path_param(directory_id)}/files/upload",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            data={
                "unique_id": unique_id,
                "display_name": display_name,
                "external_file_id": external_file_id,
            },
            files={
                "upload_file": upload_file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DirectoryFileResponse,
                    parse_obj_as(
                        type_=DirectoryFileResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def get_directory_file(
        self,
        directory_id: str,
        directory_file_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DirectoryFileResponse]:
        """
        Get a file by its directory_file_id within the specified directory. If you're trying to get a file by its unique_id, use the list endpoint with a filter instead.

        Parameters
        ----------
        directory_id : str

        directory_file_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DirectoryFileResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directories/{encode_path_param(directory_id)}/files/{encode_path_param(directory_file_id)}",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DirectoryFileResponse,
                    parse_obj_as(
                        type_=DirectoryFileResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def delete_directory_file(
        self,
        directory_id: str,
        directory_file_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Delete a file from the specified directory.

        Note: This endpoint uses directory_file_id (the internal ID). If you're trying to delete a file by its unique_id, use the list endpoint with a filter to find the directory_file_id first.

        Parameters
        ----------
        directory_id : str

        directory_file_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directories/{encode_path_param(directory_id)}/files/{encode_path_param(directory_file_id)}",
            method="DELETE",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def update_directory_file(
        self,
        directory_id: str,
        directory_file_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        unique_id: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DirectoryFileResponse]:
        """
        Update file metadata within the specified directory.

        Note: This endpoint uses directory_file_id (the internal ID). If you're trying to update a file by its unique_id, use the list endpoint with a filter to find the directory_file_id first.

        Parameters
        ----------
        directory_id : str

        directory_file_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        unique_id : typing.Optional[str]
            Updated unique identifier.

        display_name : typing.Optional[str]
            Updated display name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DirectoryFileResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directories/{encode_path_param(directory_id)}/files/{encode_path_param(directory_file_id)}",
            method="PATCH",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "unique_id": unique_id,
                "display_name": display_name,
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
                    DirectoryFileResponse,
                    parse_obj_as(
                        type_=DirectoryFileResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def list_split_jobs(
        self,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SplitJobQueryResponse]:
        """
        List document split jobs.
        Experimental: This endpoint is not yet ready for production use and is subject to change at any time.

        Parameters
        ----------
        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        page_size : typing.Optional[int]

        page_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SplitJobQueryResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/split/jobs",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
                "page_size": page_size,
                "page_token": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SplitJobQueryResponse,
                    parse_obj_as(
                        type_=SplitJobQueryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def create_split_job(
        self,
        *,
        document_input: SplitDocumentInput,
        categories: typing.Sequence[SplitCategory],
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        splitting_strategy: typing.Optional[SplitStrategy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SplitJobResponse]:
        """
        Create a document split job.
        Experimental: This endpoint is not yet ready for production use and is subject to change at any time.

        Parameters
        ----------
        document_input : SplitDocumentInput
            Document to be split.

        categories : typing.Sequence[SplitCategory]
            Categories to split the document into.

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        splitting_strategy : typing.Optional[SplitStrategy]
            Strategy for splitting the document.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SplitJobResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/split/jobs",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "document_input": convert_and_respect_annotation_metadata(
                    object_=document_input, annotation=SplitDocumentInput, direction="write"
                ),
                "categories": convert_and_respect_annotation_metadata(
                    object_=categories, annotation=typing.Sequence[SplitCategory], direction="write"
                ),
                "splitting_strategy": convert_and_respect_annotation_metadata(
                    object_=splitting_strategy, annotation=SplitStrategy, direction="write"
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
                    SplitJobResponse,
                    parse_obj_as(
                        type_=SplitJobResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def get_split_job(
        self,
        split_job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SplitJobResponse]:
        """
        Get a document split job.

        Experimental: This endpoint is not yet ready for production use and is subject to change at any time.

        Parameters
        ----------
        split_job_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SplitJobResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/split/jobs/{encode_path_param(split_job_id)}",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SplitJobResponse,
                    parse_obj_as(
                        type_=SplitJobResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def list_batch_jobs(
        self,
        *,
        directory_id: typing.Optional[str] = None,
        job_type: typing.Optional[BatchJobType] = None,
        status: typing.Optional[BatchJobStatus] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BatchJobQueryResponse]:
        """
        List all batch processing jobs for a project with optional filtering.

        Returns a paginated list of batch jobs with filters for directory, job type, and status.
        Useful for viewing job history, monitoring progress, and finding specific jobs.

        Parameters
        ----------
        directory_id : typing.Optional[str]
            Filter by directory ID

        job_type : typing.Optional[BatchJobType]
            Filter by job type (PARSE, EXTRACT, CLASSIFY)

        status : typing.Optional[BatchJobStatus]
            Filter by job status (PENDING, RUNNING, COMPLETED, FAILED, CANCELLED)

        limit : typing.Optional[int]
            Maximum number of jobs to return

        offset : typing.Optional[int]
            Number of jobs to skip for pagination

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BatchJobQueryResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/batch-processing",
            method="GET",
            params={
                "directory_id": directory_id,
                "job_type": job_type,
                "status": status,
                "limit": limit,
                "offset": offset,
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchJobQueryResponse,
                    parse_obj_as(
                        type_=BatchJobQueryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def create_batch_job(
        self,
        *,
        job_config: BatchJobCreateRequestJobConfig,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        temporal_namespace: typing.Optional[str] = None,
        directory_id: typing.Optional[str] = OMIT,
        item_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        page_size: typing.Optional[int] = OMIT,
        continue_as_new_threshold: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BatchJobResponse]:
        """
        Create a new batch processing job for a directory.

        Processes all files in the specified directory according to the job configuration.
        The job runs asynchronously and you can monitor progress using the job status endpoint.

        Parameters
        ----------
        job_config : BatchJobCreateRequestJobConfig
            Job configuration for batch processing. Can be BatchParseJobRecordCreate or ClassifyJob.

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        temporal_namespace : typing.Optional[str]

        directory_id : typing.Optional[str]
            ID of the directory containing files to process

        item_ids : typing.Optional[typing.Sequence[str]]
            List of specific item IDs to process. Either this or directory_id must be provided.

        page_size : typing.Optional[int]
            Number of files to fetch per batch from the directory (only used in directory mode)

        continue_as_new_threshold : typing.Optional[int]
            Maximum number of files to process before calling continue-as-new. If None, continue-as-new is called after every batch. (only used in directory mode)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BatchJobResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/beta/batch-processing",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "directory_id": directory_id,
                "item_ids": item_ids,
                "job_config": convert_and_respect_annotation_metadata(
                    object_=job_config, annotation=BatchJobCreateRequestJobConfig, direction="write"
                ),
                "page_size": page_size,
                "continue_as_new_threshold": continue_as_new_threshold,
            },
            headers={
                "content-type": "application/json",
                "temporal-namespace": str(temporal_namespace) if temporal_namespace is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchJobResponse,
                    parse_obj_as(
                        type_=BatchJobResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def get_batch_job_status(
        self,
        job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BatchJobStatusResponse]:
        """
        Get detailed status of a batch processing job.

        Returns current progress, file counts, and estimated completion time.

        Parameters
        ----------
        job_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BatchJobStatusResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/batch-processing/{encode_path_param(job_id)}",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchJobStatusResponse,
                    parse_obj_as(
                        type_=BatchJobStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def list_batch_job_items(
        self,
        job_id: str,
        *,
        status: typing.Optional[BatchFileStatus] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BatchItemListResponse]:
        """
        List items in a batch job with optional status filtering.

        Useful for finding failed items, viewing completed items, or debugging issues.
        Results are paginated for performance with configurable limit and offset parameters.

        Parameters
        ----------
        job_id : str

        status : typing.Optional[BatchFileStatus]
            Filter items by status

        limit : typing.Optional[int]
            Maximum number of items to return

        offset : typing.Optional[int]
            Number of items to skip

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BatchItemListResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/batch-processing/{encode_path_param(job_id)}/items",
            method="GET",
            params={
                "status": status,
                "limit": limit,
                "offset": offset,
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchItemListResponse,
                    parse_obj_as(
                        type_=BatchItemListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def cancel_batch_job(
        self,
        job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        temporal_namespace: typing.Optional[str] = None,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BatchJobCancelResponse]:
        """
        Cancel a running batch processing job.

        Stops processing and marks all pending items as cancelled. Items currently
        being processed may complete depending on their state.

        Parameters
        ----------
        job_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        temporal_namespace : typing.Optional[str]

        reason : typing.Optional[str]
            Optional reason for cancelling the job

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BatchJobCancelResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/batch-processing/{encode_path_param(job_id)}/cancel",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
                "temporal-namespace": str(temporal_namespace) if temporal_namespace is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchJobCancelResponse,
                    parse_obj_as(
                        type_=BatchJobCancelResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def get_item_processing_results(
        self,
        item_id: str,
        *,
        job_type: typing.Optional[BatchJobType] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ItemProcessingResultsResponse]:
        """
        Get all processing results for a specific item (lineage query).

        Shows complete processing history including what operations have been performed,
        with what parameters, and where outputs are stored. Useful for understanding
        what processing has already been done to avoid redundant work. Optionally filter
        by job type to see only specific processing operations.

        Parameters
        ----------
        item_id : str

        job_type : typing.Optional[BatchJobType]
            Filter results by job type

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ItemProcessingResultsResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/beta/batch-processing/items/{encode_path_param(item_id)}/processing-results",
            method="GET",
            params={
                "job_type": job_type,
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ItemProcessingResultsResponse,
                    parse_obj_as(
                        type_=ItemProcessingResultsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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


class AsyncRawBetaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_usage_metrics(
        self,
        *,
        organization_id: str,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        include_total: typing.Optional[bool] = None,
        project_id: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        event_types: typing.Optional[typing.Sequence[str]] = None,
        days: typing.Optional[typing.Sequence[str]] = None,
        day_on_or_before: typing.Optional[str] = None,
        day_on_or_after: typing.Optional[str] = None,
        event_aggregation_type: typing.Optional[str] = None,
        event_aggregation_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UsageMetricQueryResponse]:
        """
        List usage metrics with filtering and pagination.

        Parameters
        ----------
        organization_id : str

        page_size : typing.Optional[int]
            Number of items per page

        page_token : typing.Optional[str]
            Token for pagination

        include_total : typing.Optional[bool]
            Include total count in response

        project_id : typing.Optional[str]
            Filter by project ID

        user_id : typing.Optional[str]
            Filter by user ID

        event_types : typing.Optional[typing.Sequence[str]]
            Filter by event types

        days : typing.Optional[typing.Sequence[str]]
            Filter by specific days (YYYY-MM-DD)

        day_on_or_before : typing.Optional[str]
            Filter by days on or before this date (YYYY-MM-DD)

        day_on_or_after : typing.Optional[str]
            Filter by days on or after this date (YYYY-MM-DD)

        event_aggregation_type : typing.Optional[str]
            Filter by event aggregation type

        event_aggregation_key : typing.Optional[str]
            Filter by event aggregation key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UsageMetricQueryResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/usage-metrics",
            method="GET",
            params={
                "page_size": page_size,
                "page_token": page_token,
                "include_total": include_total,
                "project_id": project_id,
                "user_id": user_id,
                "event_types": event_types,
                "days": days,
                "day_on_or_before": day_on_or_before,
                "day_on_or_after": day_on_or_after,
                "event_aggregation_type": event_aggregation_type,
                "event_aggregation_key": event_aggregation_key,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UsageMetricQueryResponse,
                    parse_obj_as(
                        type_=UsageMetricQueryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def get_agent_data(
        self,
        item_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AgentData]:
        """
        Get agent data by ID.

        Parameters
        ----------
        item_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AgentData]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/agent-data/{encode_path_param(item_id)}",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AgentData,
                    parse_obj_as(
                        type_=AgentData,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def update_agent_data(
        self,
        item_id: str,
        *,
        data: typing.Dict[str, typing.Any],
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AgentData]:
        """
        Update agent data by ID (overwrites).

        Parameters
        ----------
        item_id : str

        data : typing.Dict[str, typing.Any]

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AgentData]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/agent-data/{encode_path_param(item_id)}",
            method="PUT",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "data": data,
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
                    AgentData,
                    parse_obj_as(
                        type_=AgentData,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def delete_agent_data(
        self,
        item_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, str]]:
        """
        Delete agent data by ID.

        Parameters
        ----------
        item_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, str]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/agent-data/{encode_path_param(item_id)}",
            method="DELETE",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, str],
                    parse_obj_as(
                        type_=typing.Dict[str, str],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def create_agent_data(
        self,
        *,
        deployment_name: str,
        data: typing.Dict[str, typing.Any],
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        collection: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AgentData]:
        """
        Create new agent data.

        Parameters
        ----------
        deployment_name : str

        data : typing.Dict[str, typing.Any]

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        collection : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AgentData]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/agent-data",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "deployment_name": deployment_name,
                "collection": collection,
                "data": data,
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
                    AgentData,
                    parse_obj_as(
                        type_=AgentData,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def search_agent_data_api_v1beta_agent_data_search_post(
        self,
        *,
        deployment_name: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        page_size: typing.Optional[int] = OMIT,
        page_token: typing.Optional[str] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]] = OMIT,
        order_by: typing.Optional[str] = OMIT,
        collection: typing.Optional[str] = OMIT,
        include_total: typing.Optional[bool] = OMIT,
        offset: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedResponseAgentData]:
        """
        Search agent data with filtering, sorting, and pagination.

        Parameters
        ----------
        deployment_name : str
            The agent deployment's name to search within

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        page_size : typing.Optional[int]
            The maximum number of items to return. The service may return fewer than this value. If unspecified, a default page size will be used. The maximum value is typically 1000; values above this will be coerced to the maximum.

        page_token : typing.Optional[str]
            A page token, received from a previous list call. Provide this to retrieve the subsequent page.

        filter : typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]]
            A filter object or expression that filters resources listed in the response.

        order_by : typing.Optional[str]
            A comma-separated list of fields to order by, sorted in ascending order. Use 'field_name desc' to specify descending order.

        collection : typing.Optional[str]
            The logical agent data collection to search within

        include_total : typing.Optional[bool]
            Whether to include the total number of items in the response

        offset : typing.Optional[int]
            The offset to start from. If not provided, the first page is returned

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedResponseAgentData]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/agent-data/:search",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "page_size": page_size,
                "page_token": page_token,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter,
                    annotation=typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]],
                    direction="write",
                ),
                "order_by": order_by,
                "deployment_name": deployment_name,
                "collection": collection,
                "include_total": include_total,
                "offset": offset,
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
                    PaginatedResponseAgentData,
                    parse_obj_as(
                        type_=PaginatedResponseAgentData,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def aggregate_agent_data_api_v1beta_agent_data_aggregate_post(
        self,
        *,
        deployment_name: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        page_size: typing.Optional[int] = OMIT,
        page_token: typing.Optional[str] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]] = OMIT,
        order_by: typing.Optional[str] = OMIT,
        collection: typing.Optional[str] = OMIT,
        group_by: typing.Optional[typing.Sequence[str]] = OMIT,
        count: typing.Optional[bool] = OMIT,
        first: typing.Optional[bool] = OMIT,
        offset: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedResponseAggregateGroup]:
        """
        Aggregate agent data with grouping and optional counting/first item retrieval.

        Parameters
        ----------
        deployment_name : str
            The agent deployment's name to aggregate data for

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        page_size : typing.Optional[int]
            The maximum number of items to return. The service may return fewer than this value. If unspecified, a default page size will be used. The maximum value is typically 1000; values above this will be coerced to the maximum.

        page_token : typing.Optional[str]
            A page token, received from a previous list call. Provide this to retrieve the subsequent page.

        filter : typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]]
            A filter object or expression that filters resources listed in the response.

        order_by : typing.Optional[str]
            A comma-separated list of fields to order by, sorted in ascending order. Use 'field_name desc' to specify descending order.

        collection : typing.Optional[str]
            The logical agent data collection to aggregate data for

        group_by : typing.Optional[typing.Sequence[str]]
            The fields to group by. If empty, the entire dataset is grouped on. e.g. if left out, can be used for simple count operations

        count : typing.Optional[bool]
            Whether to count the number of items in each group

        first : typing.Optional[bool]
            Whether to return the first item in each group (Sorted by created_at)

        offset : typing.Optional[int]
            The offset to start from. If not provided, the first page is returned

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedResponseAggregateGroup]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/agent-data/:aggregate",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "page_size": page_size,
                "page_token": page_token,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter,
                    annotation=typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]],
                    direction="write",
                ),
                "order_by": order_by,
                "deployment_name": deployment_name,
                "collection": collection,
                "group_by": group_by,
                "count": count,
                "first": first,
                "offset": offset,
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
                    PaginatedResponseAggregateGroup,
                    parse_obj_as(
                        type_=PaginatedResponseAggregateGroup,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def delete_agent_data_by_query_api_v1beta_agent_data_delete_post(
        self,
        *,
        deployment_name: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        collection: typing.Optional[str] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DeleteResponse]:
        """
        Bulk delete agent data by query (deployment_name, collection, optional filters).

        Parameters
        ----------
        deployment_name : str
            The agent deployment's name to delete data for

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        collection : typing.Optional[str]
            The logical agent data collection to delete from

        filter : typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]]
            Optional filters to select which items to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/agent-data/:delete",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "deployment_name": deployment_name,
                "collection": collection,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter,
                    annotation=typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]],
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
                    DeleteResponse,
                    parse_obj_as(
                        type_=DeleteResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def create_file(
        self,
        *,
        name: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        external_file_id: typing.Optional[str] = OMIT,
        file_size: typing.Optional[int] = OMIT,
        last_modified_at: typing.Optional[dt.datetime] = OMIT,
        resource_info: typing.Optional[typing.Dict[str, typing.Optional[FileCreateResourceInfoValue]]] = OMIT,
        permission_info: typing.Optional[typing.Dict[str, typing.Optional[FileCreatePermissionInfoValue]]] = OMIT,
        data_source_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[File]:
        """
        Create a new file in the project.

        Args:
            file_create: File creation data
            project: Validated project from dependency
            db: Database session

        Returns:
            The created file

        Parameters
        ----------
        name : str
            Name that will be used for created file. If possible, always include the file extension in the name.

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        external_file_id : typing.Optional[str]
            The ID of the file in the external system

        file_size : typing.Optional[int]
            Size of the file in bytes

        last_modified_at : typing.Optional[dt.datetime]
            The last modified time of the file

        resource_info : typing.Optional[typing.Dict[str, typing.Optional[FileCreateResourceInfoValue]]]
            Resource information for the file

        permission_info : typing.Optional[typing.Dict[str, typing.Optional[FileCreatePermissionInfoValue]]]
            Permission information for the file

        data_source_id : typing.Optional[str]
            The ID of the data source that the file belongs to

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[File]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/files",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "name": name,
                "external_file_id": external_file_id,
                "file_size": file_size,
                "last_modified_at": last_modified_at,
                "resource_info": convert_and_respect_annotation_metadata(
                    object_=resource_info,
                    annotation=typing.Optional[typing.Dict[str, typing.Optional[FileCreateResourceInfoValue]]],
                    direction="write",
                ),
                "permission_info": convert_and_respect_annotation_metadata(
                    object_=permission_info,
                    annotation=typing.Optional[typing.Dict[str, typing.Optional[FileCreatePermissionInfoValue]]],
                    direction="write",
                ),
                "data_source_id": data_source_id,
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
                    File,
                    parse_obj_as(
                        type_=File,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def upsert_file(
        self,
        *,
        name: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        external_file_id: typing.Optional[str] = OMIT,
        file_size: typing.Optional[int] = OMIT,
        last_modified_at: typing.Optional[dt.datetime] = OMIT,
        resource_info: typing.Optional[typing.Dict[str, typing.Optional[FileCreateResourceInfoValue]]] = OMIT,
        permission_info: typing.Optional[typing.Dict[str, typing.Optional[FileCreatePermissionInfoValue]]] = OMIT,
        data_source_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[File]:
        """
        Upsert a file (create or update if exists) in the project.

        Args:
            file_create: File creation/update data
            project: Validated project from dependency
            db: Database session

        Returns:
            The upserted file

        Parameters
        ----------
        name : str
            Name that will be used for created file. If possible, always include the file extension in the name.

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        external_file_id : typing.Optional[str]
            The ID of the file in the external system

        file_size : typing.Optional[int]
            Size of the file in bytes

        last_modified_at : typing.Optional[dt.datetime]
            The last modified time of the file

        resource_info : typing.Optional[typing.Dict[str, typing.Optional[FileCreateResourceInfoValue]]]
            Resource information for the file

        permission_info : typing.Optional[typing.Dict[str, typing.Optional[FileCreatePermissionInfoValue]]]
            Permission information for the file

        data_source_id : typing.Optional[str]
            The ID of the data source that the file belongs to

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[File]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/files",
            method="PUT",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "name": name,
                "external_file_id": external_file_id,
                "file_size": file_size,
                "last_modified_at": last_modified_at,
                "resource_info": convert_and_respect_annotation_metadata(
                    object_=resource_info,
                    annotation=typing.Optional[typing.Dict[str, typing.Optional[FileCreateResourceInfoValue]]],
                    direction="write",
                ),
                "permission_info": convert_and_respect_annotation_metadata(
                    object_=permission_info,
                    annotation=typing.Optional[typing.Dict[str, typing.Optional[FileCreatePermissionInfoValue]]],
                    direction="write",
                ),
                "data_source_id": data_source_id,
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
                    File,
                    parse_obj_as(
                        type_=File,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def query_files(
        self,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        page_size: typing.Optional[int] = OMIT,
        page_token: typing.Optional[str] = OMIT,
        filter: typing.Optional[FileFilter] = OMIT,
        order_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FileQueryResponse]:
        """
        Query files with flexible filtering and pagination.

        Args:
            request: The query request with filters and pagination
            project: Validated project from dependency
            db: Database session

        Returns:
            Paginated response with files

        Parameters
        ----------
        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        page_size : typing.Optional[int]
            The maximum number of items to return. The service may return fewer than this value. If unspecified, a default page size will be used. The maximum value is typically 1000; values above this will be coerced to the maximum.

        page_token : typing.Optional[str]
            A page token, received from a previous list call. Provide this to retrieve the subsequent page.

        filter : typing.Optional[FileFilter]
            A filter object or expression that filters resources listed in the response.

        order_by : typing.Optional[str]
            A comma-separated list of fields to order by, sorted in ascending order. Use 'field_name desc' to specify descending order.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FileQueryResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/files/query",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "page_size": page_size,
                "page_token": page_token,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=typing.Optional[FileFilter], direction="write"
                ),
                "order_by": order_by,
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
                    FileQueryResponse,
                    parse_obj_as(
                        type_=FileQueryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def delete_file(
        self,
        file_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Delete a single file from the project.

        Args:
            file_id: The ID of the file to delete
            project: Validated project from dependency
            db: Database session

        Returns:
            None (204 No Content on success)

        Parameters
        ----------
        file_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/files/{encode_path_param(file_id)}",
            method="DELETE",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def list_parse_configurations(
        self,
        *,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        creator: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ParseConfigurationQueryResponse]:
        """
        List parse configurations for the current project.

        Args:
            project: Validated project from dependency
            user: Current user
            db: Database session
            page_size: Number of items per page
            page_token: Token for pagination
            name: Filter by configuration name
            creator: Filter by creator
            version: Filter by version

        Returns:
            Paginated response with parse configurations

        Parameters
        ----------
        page_size : typing.Optional[int]

        page_token : typing.Optional[str]

        name : typing.Optional[str]

        creator : typing.Optional[str]

        version : typing.Optional[str]

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ParseConfigurationQueryResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/parse-configurations",
            method="GET",
            params={
                "page_size": page_size,
                "page_token": page_token,
                "name": name,
                "creator": creator,
                "version": version,
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ParseConfigurationQueryResponse,
                    parse_obj_as(
                        type_=ParseConfigurationQueryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def create_parse_configuration(
        self,
        *,
        name: str,
        version: str,
        parameters: LlamaParseParameters,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        source_type: typing.Optional[str] = OMIT,
        source_id: typing.Optional[str] = OMIT,
        creator: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ParseConfiguration]:
        """
        Create a new parse configuration.

        Args:
            config_create: Parse configuration creation data
            project: Validated project from dependency
            user: Current user
            db: Database session

        Returns:
            The created parse configuration

        Parameters
        ----------
        name : str
            Name of the parse configuration

        version : str
            Version of the configuration

        parameters : LlamaParseParameters
            LlamaParseParameters configuration

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        source_type : typing.Optional[str]
            Type of the source (e.g., 'project')

        source_id : typing.Optional[str]
            ID of the source

        creator : typing.Optional[str]
            Creator of the configuration

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ParseConfiguration]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/parse-configurations",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "name": name,
                "source_type": source_type,
                "source_id": source_id,
                "creator": creator,
                "version": version,
                "parameters": convert_and_respect_annotation_metadata(
                    object_=parameters, annotation=LlamaParseParameters, direction="write"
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
                    ParseConfiguration,
                    parse_obj_as(
                        type_=ParseConfiguration,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def get_parse_configuration(
        self,
        config_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ParseConfiguration]:
        """
        Get a parse configuration by ID.

        Args:
            config_id: The ID of the parse configuration
            project: Validated project from dependency
            user: Current user
            db: Database session

        Returns:
            The parse configuration

        Parameters
        ----------
        config_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ParseConfiguration]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/parse-configurations/{encode_path_param(config_id)}",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ParseConfiguration,
                    parse_obj_as(
                        type_=ParseConfiguration,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def update_parse_configuration(
        self,
        config_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        parameters: typing.Optional[LlamaParseParameters] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ParseConfiguration]:
        """
        Update a parse configuration.

        Args:
            config_id: The ID of the parse configuration to update
            config_update: Update data
            project: Validated project from dependency
            user: Current user
            db: Database session

        Returns:
            The updated parse configuration

        Parameters
        ----------
        config_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        parameters : typing.Optional[LlamaParseParameters]
            Updated LlamaParseParameters configuration

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ParseConfiguration]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/parse-configurations/{encode_path_param(config_id)}",
            method="PUT",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "parameters": convert_and_respect_annotation_metadata(
                    object_=parameters, annotation=typing.Optional[LlamaParseParameters], direction="write"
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
                    ParseConfiguration,
                    parse_obj_as(
                        type_=ParseConfiguration,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def delete_parse_configuration(
        self,
        config_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Delete a parse configuration.

        Args:
            config_id: The ID of the parse configuration to delete
            project: Validated project from dependency
            user: Current user
            db: Database session

        Parameters
        ----------
        config_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/parse-configurations/{encode_path_param(config_id)}",
            method="DELETE",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def list_spreadsheet_jobs(
        self,
        *,
        include_results: typing.Optional[bool] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedResponseSpreadsheetJob]:
        """
        List spreadsheet parsing jobs.
        Experimental: This endpoint is not yet ready for production use and is subject to change at any time.

        Parameters
        ----------
        include_results : typing.Optional[bool]

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        page_size : typing.Optional[int]

        page_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedResponseSpreadsheetJob]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/sheets/jobs",
            method="GET",
            params={
                "include_results": include_results,
                "project_id": project_id,
                "organization_id": organization_id,
                "page_size": page_size,
                "page_token": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedResponseSpreadsheetJob,
                    parse_obj_as(
                        type_=PaginatedResponseSpreadsheetJob,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def create_spreadsheet_job(
        self,
        *,
        file_id: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        config: typing.Optional[SpreadsheetParsingConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SpreadsheetJob]:
        """
        Create a spreadsheet parsing job.
        Experimental: This endpoint is not yet ready for production use and is subject to change at any time.

        Parameters
        ----------
        file_id : str
            The ID of the file to parse

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        config : typing.Optional[SpreadsheetParsingConfig]
            Configuration for the parsing job

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SpreadsheetJob]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/sheets/jobs",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "file_id": file_id,
                "config": convert_and_respect_annotation_metadata(
                    object_=config, annotation=SpreadsheetParsingConfig, direction="write"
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
                    SpreadsheetJob,
                    parse_obj_as(
                        type_=SpreadsheetJob,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def get_spreadsheet_job(
        self,
        spreadsheet_job_id: str,
        *,
        include_results: typing.Optional[bool] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SpreadsheetJob]:
        """
        Get a spreadsheet parsing job.

        When include_results=True (default), the response will include extracted regions and results
        if the job is complete, eliminating the need for a separate /results call.

        Experimental: This endpoint is not yet ready for production use and is subject to change at any time.

        Parameters
        ----------
        spreadsheet_job_id : str

        include_results : typing.Optional[bool]

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SpreadsheetJob]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/sheets/jobs/{encode_path_param(spreadsheet_job_id)}",
            method="GET",
            params={
                "include_results": include_results,
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SpreadsheetJob,
                    parse_obj_as(
                        type_=SpreadsheetJob,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def delete_spreadsheet_job(
        self,
        spreadsheet_job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Delete a spreadsheet parsing job and its associated data.
        Experimental: This endpoint is not yet ready for production use and is subject to change at any time.

        Parameters
        ----------
        spreadsheet_job_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/sheets/jobs/{encode_path_param(spreadsheet_job_id)}",
            method="DELETE",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def get_result_region(
        self,
        spreadsheet_job_id: str,
        region_id: str,
        region_type: SpreadsheetResultType,
        *,
        expires_at_seconds: typing.Optional[int] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PresignedUrl]:
        """
        Generate a presigned URL to download a specific extracted region.
        Experimental: This endpoint is not yet ready for production use and is subject to change at any time.

        Parameters
        ----------
        spreadsheet_job_id : str

        region_id : str

        region_type : SpreadsheetResultType

        expires_at_seconds : typing.Optional[int]

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PresignedUrl]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/sheets/jobs/{encode_path_param(spreadsheet_job_id)}/regions/{encode_path_param(region_id)}/result/{encode_path_param(region_type)}",
            method="GET",
            params={
                "expires_at_seconds": expires_at_seconds,
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PresignedUrl,
                    parse_obj_as(
                        type_=PresignedUrl,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def list_directories(
        self,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        data_source_id: typing.Optional[str] = None,
        include_deleted: typing.Optional[bool] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DirectoryQueryResponse]:
        """
        Parameters
        ----------
        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        name : typing.Optional[str]

        data_source_id : typing.Optional[str]

        include_deleted : typing.Optional[bool]

        page_size : typing.Optional[int]

        page_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DirectoryQueryResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/directories",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
                "name": name,
                "data_source_id": data_source_id,
                "include_deleted": include_deleted,
                "page_size": page_size,
                "page_token": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DirectoryQueryResponse,
                    parse_obj_as(
                        type_=DirectoryQueryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def create_directory(
        self,
        *,
        name: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        description: typing.Optional[str] = OMIT,
        data_source_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DirectoryResponse]:
        """
        Create a new directory within the specified project.

        If data_source_id is provided, validates that the data source exists
        and belongs to the same project.

        Parameters
        ----------
        name : str
            Human-readable name for the directory.

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        description : typing.Optional[str]
            Optional description shown to users.

        data_source_id : typing.Optional[str]
            Optional data source id the directory syncs from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DirectoryResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/directories",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "name": name,
                "description": description,
                "data_source_id": data_source_id,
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
                    DirectoryResponse,
                    parse_obj_as(
                        type_=DirectoryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def get_directory(
        self,
        directory_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DirectoryResponse]:
        """
        Retrieve a directory by its identifier.

        Parameters
        ----------
        directory_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DirectoryResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directories/{encode_path_param(directory_id)}",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DirectoryResponse,
                    parse_obj_as(
                        type_=DirectoryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def delete_directory(
        self,
        directory_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Permanently delete a directory.

        Parameters
        ----------
        directory_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directories/{encode_path_param(directory_id)}",
            method="DELETE",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def update_directory(
        self,
        directory_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DirectoryResponse]:
        """
        Update directory metadata.

        Parameters
        ----------
        directory_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        name : typing.Optional[str]
            Updated name for the directory.

        description : typing.Optional[str]
            Updated description for the directory.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DirectoryResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directories/{encode_path_param(directory_id)}",
            method="PATCH",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "name": name,
                "description": description,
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
                    DirectoryResponse,
                    parse_obj_as(
                        type_=DirectoryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def create_directory_sync_job(
        self,
        *,
        directory_id: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DirectorySyncJobResponse]:
        """
        Create a new directory sync job.

        Parameters
        ----------
        directory_id : str
            Directory being processed

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DirectorySyncJobResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/directory-sync-jobs/",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "directory_id": directory_id,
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
                    DirectorySyncJobResponse,
                    parse_obj_as(
                        type_=DirectorySyncJobResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def get_directory_sync_job(
        self,
        job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DirectorySyncJobResponse]:
        """
        Get a directory sync job by ID.

        Parameters
        ----------
        job_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DirectorySyncJobResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directory-sync-jobs/{encode_path_param(job_id)}",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DirectorySyncJobResponse,
                    parse_obj_as(
                        type_=DirectorySyncJobResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def list_directory_files(
        self,
        directory_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        display_name: typing.Optional[str] = None,
        display_name_contains: typing.Optional[str] = None,
        unique_id: typing.Optional[str] = None,
        file_id: typing.Optional[str] = None,
        include_deleted: typing.Optional[bool] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DirectoryFileQueryResponse]:
        """
        List all files within the specified directory with optional filtering and pagination.

        Parameters
        ----------
        directory_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        display_name : typing.Optional[str]

        display_name_contains : typing.Optional[str]

        unique_id : typing.Optional[str]

        file_id : typing.Optional[str]

        include_deleted : typing.Optional[bool]

        page_size : typing.Optional[int]

        page_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DirectoryFileQueryResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directories/{encode_path_param(directory_id)}/files",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
                "display_name": display_name,
                "display_name_contains": display_name_contains,
                "unique_id": unique_id,
                "file_id": file_id,
                "include_deleted": include_deleted,
                "page_size": page_size,
                "page_token": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DirectoryFileQueryResponse,
                    parse_obj_as(
                        type_=DirectoryFileQueryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def add_directory_file(
        self,
        directory_id: str,
        *,
        file_id: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        unique_id: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DirectoryFileResponse]:
        """
        Create a new file within the specified directory.

        The directory must exist and belong to the project passed in.
        The file_id must be provided and exist in the project.

        Parameters
        ----------
        directory_id : str

        file_id : str
            File ID for the storage location (required).

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        unique_id : typing.Optional[str]
            Unique identifier for the file in the directory. If not provided, will use the file's external_file_id or name.

        display_name : typing.Optional[str]
            Display name for the file. If not provided, will use the file's name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DirectoryFileResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directories/{encode_path_param(directory_id)}/files",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "file_id": file_id,
                "unique_id": unique_id,
                "display_name": display_name,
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
                    DirectoryFileResponse,
                    parse_obj_as(
                        type_=DirectoryFileResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def upload_file_to_directory(
        self,
        directory_id: str,
        *,
        upload_file: core.File,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        unique_id: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        external_file_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DirectoryFileResponse]:
        """
        Upload a file directly to a directory.

        Uploads a file and creates a directory file entry in a single operation.
        If unique_id or display_name are not provided, they will be derived from the file metadata.

        Parameters
        ----------
        directory_id : str

        upload_file : core.File
            See core.File for more documentation

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        unique_id : typing.Optional[str]

        display_name : typing.Optional[str]

        external_file_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DirectoryFileResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directories/{encode_path_param(directory_id)}/files/upload",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            data={
                "unique_id": unique_id,
                "display_name": display_name,
                "external_file_id": external_file_id,
            },
            files={
                "upload_file": upload_file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DirectoryFileResponse,
                    parse_obj_as(
                        type_=DirectoryFileResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def get_directory_file(
        self,
        directory_id: str,
        directory_file_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DirectoryFileResponse]:
        """
        Get a file by its directory_file_id within the specified directory. If you're trying to get a file by its unique_id, use the list endpoint with a filter instead.

        Parameters
        ----------
        directory_id : str

        directory_file_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DirectoryFileResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directories/{encode_path_param(directory_id)}/files/{encode_path_param(directory_file_id)}",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DirectoryFileResponse,
                    parse_obj_as(
                        type_=DirectoryFileResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def delete_directory_file(
        self,
        directory_id: str,
        directory_file_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Delete a file from the specified directory.

        Note: This endpoint uses directory_file_id (the internal ID). If you're trying to delete a file by its unique_id, use the list endpoint with a filter to find the directory_file_id first.

        Parameters
        ----------
        directory_id : str

        directory_file_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directories/{encode_path_param(directory_id)}/files/{encode_path_param(directory_file_id)}",
            method="DELETE",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def update_directory_file(
        self,
        directory_id: str,
        directory_file_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        unique_id: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DirectoryFileResponse]:
        """
        Update file metadata within the specified directory.

        Note: This endpoint uses directory_file_id (the internal ID). If you're trying to update a file by its unique_id, use the list endpoint with a filter to find the directory_file_id first.

        Parameters
        ----------
        directory_id : str

        directory_file_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        unique_id : typing.Optional[str]
            Updated unique identifier.

        display_name : typing.Optional[str]
            Updated display name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DirectoryFileResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/directories/{encode_path_param(directory_id)}/files/{encode_path_param(directory_file_id)}",
            method="PATCH",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "unique_id": unique_id,
                "display_name": display_name,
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
                    DirectoryFileResponse,
                    parse_obj_as(
                        type_=DirectoryFileResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def list_split_jobs(
        self,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SplitJobQueryResponse]:
        """
        List document split jobs.
        Experimental: This endpoint is not yet ready for production use and is subject to change at any time.

        Parameters
        ----------
        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        page_size : typing.Optional[int]

        page_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SplitJobQueryResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/split/jobs",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
                "page_size": page_size,
                "page_token": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SplitJobQueryResponse,
                    parse_obj_as(
                        type_=SplitJobQueryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def create_split_job(
        self,
        *,
        document_input: SplitDocumentInput,
        categories: typing.Sequence[SplitCategory],
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        splitting_strategy: typing.Optional[SplitStrategy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SplitJobResponse]:
        """
        Create a document split job.
        Experimental: This endpoint is not yet ready for production use and is subject to change at any time.

        Parameters
        ----------
        document_input : SplitDocumentInput
            Document to be split.

        categories : typing.Sequence[SplitCategory]
            Categories to split the document into.

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        splitting_strategy : typing.Optional[SplitStrategy]
            Strategy for splitting the document.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SplitJobResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/split/jobs",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "document_input": convert_and_respect_annotation_metadata(
                    object_=document_input, annotation=SplitDocumentInput, direction="write"
                ),
                "categories": convert_and_respect_annotation_metadata(
                    object_=categories, annotation=typing.Sequence[SplitCategory], direction="write"
                ),
                "splitting_strategy": convert_and_respect_annotation_metadata(
                    object_=splitting_strategy, annotation=SplitStrategy, direction="write"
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
                    SplitJobResponse,
                    parse_obj_as(
                        type_=SplitJobResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def get_split_job(
        self,
        split_job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SplitJobResponse]:
        """
        Get a document split job.

        Experimental: This endpoint is not yet ready for production use and is subject to change at any time.

        Parameters
        ----------
        split_job_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SplitJobResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/split/jobs/{encode_path_param(split_job_id)}",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SplitJobResponse,
                    parse_obj_as(
                        type_=SplitJobResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def list_batch_jobs(
        self,
        *,
        directory_id: typing.Optional[str] = None,
        job_type: typing.Optional[BatchJobType] = None,
        status: typing.Optional[BatchJobStatus] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BatchJobQueryResponse]:
        """
        List all batch processing jobs for a project with optional filtering.

        Returns a paginated list of batch jobs with filters for directory, job type, and status.
        Useful for viewing job history, monitoring progress, and finding specific jobs.

        Parameters
        ----------
        directory_id : typing.Optional[str]
            Filter by directory ID

        job_type : typing.Optional[BatchJobType]
            Filter by job type (PARSE, EXTRACT, CLASSIFY)

        status : typing.Optional[BatchJobStatus]
            Filter by job status (PENDING, RUNNING, COMPLETED, FAILED, CANCELLED)

        limit : typing.Optional[int]
            Maximum number of jobs to return

        offset : typing.Optional[int]
            Number of jobs to skip for pagination

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BatchJobQueryResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/batch-processing",
            method="GET",
            params={
                "directory_id": directory_id,
                "job_type": job_type,
                "status": status,
                "limit": limit,
                "offset": offset,
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchJobQueryResponse,
                    parse_obj_as(
                        type_=BatchJobQueryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def create_batch_job(
        self,
        *,
        job_config: BatchJobCreateRequestJobConfig,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        temporal_namespace: typing.Optional[str] = None,
        directory_id: typing.Optional[str] = OMIT,
        item_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        page_size: typing.Optional[int] = OMIT,
        continue_as_new_threshold: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BatchJobResponse]:
        """
        Create a new batch processing job for a directory.

        Processes all files in the specified directory according to the job configuration.
        The job runs asynchronously and you can monitor progress using the job status endpoint.

        Parameters
        ----------
        job_config : BatchJobCreateRequestJobConfig
            Job configuration for batch processing. Can be BatchParseJobRecordCreate or ClassifyJob.

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        temporal_namespace : typing.Optional[str]

        directory_id : typing.Optional[str]
            ID of the directory containing files to process

        item_ids : typing.Optional[typing.Sequence[str]]
            List of specific item IDs to process. Either this or directory_id must be provided.

        page_size : typing.Optional[int]
            Number of files to fetch per batch from the directory (only used in directory mode)

        continue_as_new_threshold : typing.Optional[int]
            Maximum number of files to process before calling continue-as-new. If None, continue-as-new is called after every batch. (only used in directory mode)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BatchJobResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/beta/batch-processing",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "directory_id": directory_id,
                "item_ids": item_ids,
                "job_config": convert_and_respect_annotation_metadata(
                    object_=job_config, annotation=BatchJobCreateRequestJobConfig, direction="write"
                ),
                "page_size": page_size,
                "continue_as_new_threshold": continue_as_new_threshold,
            },
            headers={
                "content-type": "application/json",
                "temporal-namespace": str(temporal_namespace) if temporal_namespace is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchJobResponse,
                    parse_obj_as(
                        type_=BatchJobResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def get_batch_job_status(
        self,
        job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BatchJobStatusResponse]:
        """
        Get detailed status of a batch processing job.

        Returns current progress, file counts, and estimated completion time.

        Parameters
        ----------
        job_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BatchJobStatusResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/batch-processing/{encode_path_param(job_id)}",
            method="GET",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchJobStatusResponse,
                    parse_obj_as(
                        type_=BatchJobStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def list_batch_job_items(
        self,
        job_id: str,
        *,
        status: typing.Optional[BatchFileStatus] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BatchItemListResponse]:
        """
        List items in a batch job with optional status filtering.

        Useful for finding failed items, viewing completed items, or debugging issues.
        Results are paginated for performance with configurable limit and offset parameters.

        Parameters
        ----------
        job_id : str

        status : typing.Optional[BatchFileStatus]
            Filter items by status

        limit : typing.Optional[int]
            Maximum number of items to return

        offset : typing.Optional[int]
            Number of items to skip

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BatchItemListResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/batch-processing/{encode_path_param(job_id)}/items",
            method="GET",
            params={
                "status": status,
                "limit": limit,
                "offset": offset,
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchItemListResponse,
                    parse_obj_as(
                        type_=BatchItemListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def cancel_batch_job(
        self,
        job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        temporal_namespace: typing.Optional[str] = None,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BatchJobCancelResponse]:
        """
        Cancel a running batch processing job.

        Stops processing and marks all pending items as cancelled. Items currently
        being processed may complete depending on their state.

        Parameters
        ----------
        job_id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        temporal_namespace : typing.Optional[str]

        reason : typing.Optional[str]
            Optional reason for cancelling the job

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BatchJobCancelResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/batch-processing/{encode_path_param(job_id)}/cancel",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
                "temporal-namespace": str(temporal_namespace) if temporal_namespace is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchJobCancelResponse,
                    parse_obj_as(
                        type_=BatchJobCancelResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def get_item_processing_results(
        self,
        item_id: str,
        *,
        job_type: typing.Optional[BatchJobType] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ItemProcessingResultsResponse]:
        """
        Get all processing results for a specific item (lineage query).

        Shows complete processing history including what operations have been performed,
        with what parameters, and where outputs are stored. Useful for understanding
        what processing has already been done to avoid redundant work. Optionally filter
        by job type to see only specific processing operations.

        Parameters
        ----------
        item_id : str

        job_type : typing.Optional[BatchJobType]
            Filter results by job type

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ItemProcessingResultsResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/beta/batch-processing/items/{encode_path_param(item_id)}/processing-results",
            method="GET",
            params={
                "job_type": job_type,
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ItemProcessingResultsResponse,
                    parse_obj_as(
                        type_=ItemProcessingResultsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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
