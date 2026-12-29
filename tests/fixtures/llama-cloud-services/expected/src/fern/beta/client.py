

import datetime as dt
import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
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
from .raw_client import AsyncRawBetaClient, RawBetaClient
from .types.batch_job_create_request_job_config import BatchJobCreateRequestJobConfig


OMIT = typing.cast(typing.Any, ...)


class BetaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBetaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBetaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBetaClient
        """
        return self._raw_client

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
    ) -> UsageMetricQueryResponse:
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
        UsageMetricQueryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.list_usage_metrics(
            organization_id="organization_id",
        )
        """
        _response = self._raw_client.list_usage_metrics(
            organization_id=organization_id,
            page_size=page_size,
            page_token=page_token,
            include_total=include_total,
            project_id=project_id,
            user_id=user_id,
            event_types=event_types,
            days=days,
            day_on_or_before=day_on_or_before,
            day_on_or_after=day_on_or_after,
            event_aggregation_type=event_aggregation_type,
            event_aggregation_key=event_aggregation_key,
            request_options=request_options,
        )
        return _response.data

    def get_agent_data(
        self,
        item_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentData:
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
        AgentData
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.get_agent_data(
            item_id="item_id",
        )
        """
        _response = self._raw_client.get_agent_data(
            item_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    def update_agent_data(
        self,
        item_id: str,
        *,
        data: typing.Dict[str, typing.Any],
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentData:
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
        AgentData
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.update_agent_data(
            item_id="item_id",
            data={"key": "value"},
        )
        """
        _response = self._raw_client.update_agent_data(
            item_id, data=data, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    def delete_agent_data(
        self,
        item_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, str]:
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
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.delete_agent_data(
            item_id="item_id",
        )
        """
        _response = self._raw_client.delete_agent_data(
            item_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    def create_agent_data(
        self,
        *,
        deployment_name: str,
        data: typing.Dict[str, typing.Any],
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        collection: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentData:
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
        AgentData
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.create_agent_data(
            deployment_name="deployment_name",
            data={"key": "value"},
        )
        """
        _response = self._raw_client.create_agent_data(
            deployment_name=deployment_name,
            data=data,
            project_id=project_id,
            organization_id=organization_id,
            collection=collection,
            request_options=request_options,
        )
        return _response.data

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
    ) -> PaginatedResponseAgentData:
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
        PaginatedResponseAgentData
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.search_agent_data_api_v1beta_agent_data_search_post(
            deployment_name="deployment_name",
        )
        """
        _response = self._raw_client.search_agent_data_api_v1beta_agent_data_search_post(
            deployment_name=deployment_name,
            project_id=project_id,
            organization_id=organization_id,
            page_size=page_size,
            page_token=page_token,
            filter=filter,
            order_by=order_by,
            collection=collection,
            include_total=include_total,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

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
    ) -> PaginatedResponseAggregateGroup:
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
        PaginatedResponseAggregateGroup
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.aggregate_agent_data_api_v1beta_agent_data_aggregate_post(
            deployment_name="deployment_name",
        )
        """
        _response = self._raw_client.aggregate_agent_data_api_v1beta_agent_data_aggregate_post(
            deployment_name=deployment_name,
            project_id=project_id,
            organization_id=organization_id,
            page_size=page_size,
            page_token=page_token,
            filter=filter,
            order_by=order_by,
            collection=collection,
            group_by=group_by,
            count=count,
            first=first,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    def delete_agent_data_by_query_api_v1beta_agent_data_delete_post(
        self,
        *,
        deployment_name: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        collection: typing.Optional[str] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeleteResponse:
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
        DeleteResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.delete_agent_data_by_query_api_v1beta_agent_data_delete_post(
            deployment_name="deployment_name",
        )
        """
        _response = self._raw_client.delete_agent_data_by_query_api_v1beta_agent_data_delete_post(
            deployment_name=deployment_name,
            project_id=project_id,
            organization_id=organization_id,
            collection=collection,
            filter=filter,
            request_options=request_options,
        )
        return _response.data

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
    ) -> File:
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
        File
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.create_file(
            name="name",
        )
        """
        _response = self._raw_client.create_file(
            name=name,
            project_id=project_id,
            organization_id=organization_id,
            external_file_id=external_file_id,
            file_size=file_size,
            last_modified_at=last_modified_at,
            resource_info=resource_info,
            permission_info=permission_info,
            data_source_id=data_source_id,
            request_options=request_options,
        )
        return _response.data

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
    ) -> File:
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
        File
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.upsert_file(
            name="name",
        )
        """
        _response = self._raw_client.upsert_file(
            name=name,
            project_id=project_id,
            organization_id=organization_id,
            external_file_id=external_file_id,
            file_size=file_size,
            last_modified_at=last_modified_at,
            resource_info=resource_info,
            permission_info=permission_info,
            data_source_id=data_source_id,
            request_options=request_options,
        )
        return _response.data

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
    ) -> FileQueryResponse:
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
        FileQueryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.query_files()
        """
        _response = self._raw_client.query_files(
            project_id=project_id,
            organization_id=organization_id,
            page_size=page_size,
            page_token=page_token,
            filter=filter,
            order_by=order_by,
            request_options=request_options,
        )
        return _response.data

    def delete_file(
        self,
        file_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.delete_file(
            file_id="file_id",
        )
        """
        _response = self._raw_client.delete_file(
            file_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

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
    ) -> ParseConfigurationQueryResponse:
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
        ParseConfigurationQueryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.list_parse_configurations()
        """
        _response = self._raw_client.list_parse_configurations(
            page_size=page_size,
            page_token=page_token,
            name=name,
            creator=creator,
            version=version,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ParseConfiguration:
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
        ParseConfiguration
            Successful Response

        Examples
        --------
        from fern import FernApi, LlamaParseParameters

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.create_parse_configuration(
            name="name",
            version="version",
            parameters=LlamaParseParameters(),
        )
        """
        _response = self._raw_client.create_parse_configuration(
            name=name,
            version=version,
            parameters=parameters,
            project_id=project_id,
            organization_id=organization_id,
            source_type=source_type,
            source_id=source_id,
            creator=creator,
            request_options=request_options,
        )
        return _response.data

    def get_parse_configuration(
        self,
        config_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParseConfiguration:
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
        ParseConfiguration
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.get_parse_configuration(
            config_id="config_id",
        )
        """
        _response = self._raw_client.get_parse_configuration(
            config_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    def update_parse_configuration(
        self,
        config_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        parameters: typing.Optional[LlamaParseParameters] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParseConfiguration:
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
        ParseConfiguration
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.update_parse_configuration(
            config_id="config_id",
        )
        """
        _response = self._raw_client.update_parse_configuration(
            config_id,
            project_id=project_id,
            organization_id=organization_id,
            parameters=parameters,
            request_options=request_options,
        )
        return _response.data

    def delete_parse_configuration(
        self,
        config_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.delete_parse_configuration(
            config_id="config_id",
        )
        """
        _response = self._raw_client.delete_parse_configuration(
            config_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    def list_spreadsheet_jobs(
        self,
        *,
        include_results: typing.Optional[bool] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedResponseSpreadsheetJob:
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
        PaginatedResponseSpreadsheetJob
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.list_spreadsheet_jobs()
        """
        _response = self._raw_client.list_spreadsheet_jobs(
            include_results=include_results,
            project_id=project_id,
            organization_id=organization_id,
            page_size=page_size,
            page_token=page_token,
            request_options=request_options,
        )
        return _response.data

    def create_spreadsheet_job(
        self,
        *,
        file_id: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        config: typing.Optional[SpreadsheetParsingConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SpreadsheetJob:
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
        SpreadsheetJob
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.create_spreadsheet_job(
            file_id="file_id",
        )
        """
        _response = self._raw_client.create_spreadsheet_job(
            file_id=file_id,
            project_id=project_id,
            organization_id=organization_id,
            config=config,
            request_options=request_options,
        )
        return _response.data

    def get_spreadsheet_job(
        self,
        spreadsheet_job_id: str,
        *,
        include_results: typing.Optional[bool] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SpreadsheetJob:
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
        SpreadsheetJob
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.get_spreadsheet_job(
            spreadsheet_job_id="spreadsheet_job_id",
        )
        """
        _response = self._raw_client.get_spreadsheet_job(
            spreadsheet_job_id,
            include_results=include_results,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

    def delete_spreadsheet_job(
        self,
        spreadsheet_job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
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
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.delete_spreadsheet_job(
            spreadsheet_job_id="spreadsheet_job_id",
        )
        """
        _response = self._raw_client.delete_spreadsheet_job(
            spreadsheet_job_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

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
    ) -> PresignedUrl:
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
        PresignedUrl
            Successful Response

        Examples
        --------
        from fern import FernApi, SpreadsheetResultType

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.get_result_region(
            spreadsheet_job_id="spreadsheet_job_id",
            region_id="region_id",
            region_type=SpreadsheetResultType.TABLE,
        )
        """
        _response = self._raw_client.get_result_region(
            spreadsheet_job_id,
            region_id,
            region_type,
            expires_at_seconds=expires_at_seconds,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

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
    ) -> DirectoryQueryResponse:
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
        DirectoryQueryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.list_directories()
        """
        _response = self._raw_client.list_directories(
            project_id=project_id,
            organization_id=organization_id,
            name=name,
            data_source_id=data_source_id,
            include_deleted=include_deleted,
            page_size=page_size,
            page_token=page_token,
            request_options=request_options,
        )
        return _response.data

    def create_directory(
        self,
        *,
        name: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        description: typing.Optional[str] = OMIT,
        data_source_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DirectoryResponse:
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
        DirectoryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.create_directory(
            name="name",
        )
        """
        _response = self._raw_client.create_directory(
            name=name,
            project_id=project_id,
            organization_id=organization_id,
            description=description,
            data_source_id=data_source_id,
            request_options=request_options,
        )
        return _response.data

    def get_directory(
        self,
        directory_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DirectoryResponse:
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
        DirectoryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.get_directory(
            directory_id="directory_id",
        )
        """
        _response = self._raw_client.get_directory(
            directory_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    def delete_directory(
        self,
        directory_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.delete_directory(
            directory_id="directory_id",
        )
        """
        _response = self._raw_client.delete_directory(
            directory_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    def update_directory(
        self,
        directory_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DirectoryResponse:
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
        DirectoryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.update_directory(
            directory_id="directory_id",
        )
        """
        _response = self._raw_client.update_directory(
            directory_id,
            project_id=project_id,
            organization_id=organization_id,
            name=name,
            description=description,
            request_options=request_options,
        )
        return _response.data

    def create_directory_sync_job(
        self,
        *,
        directory_id: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DirectorySyncJobResponse:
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
        DirectorySyncJobResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.create_directory_sync_job(
            directory_id="directory_id",
        )
        """
        _response = self._raw_client.create_directory_sync_job(
            directory_id=directory_id,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

    def get_directory_sync_job(
        self,
        job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DirectorySyncJobResponse:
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
        DirectorySyncJobResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.get_directory_sync_job(
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_directory_sync_job(
            job_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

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
    ) -> DirectoryFileQueryResponse:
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
        DirectoryFileQueryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.list_directory_files(
            directory_id="directory_id",
        )
        """
        _response = self._raw_client.list_directory_files(
            directory_id,
            project_id=project_id,
            organization_id=organization_id,
            display_name=display_name,
            display_name_contains=display_name_contains,
            unique_id=unique_id,
            file_id=file_id,
            include_deleted=include_deleted,
            page_size=page_size,
            page_token=page_token,
            request_options=request_options,
        )
        return _response.data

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
    ) -> DirectoryFileResponse:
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
        DirectoryFileResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.add_directory_file(
            directory_id="directory_id",
            file_id="file_id",
        )
        """
        _response = self._raw_client.add_directory_file(
            directory_id,
            file_id=file_id,
            project_id=project_id,
            organization_id=organization_id,
            unique_id=unique_id,
            display_name=display_name,
            request_options=request_options,
        )
        return _response.data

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
    ) -> DirectoryFileResponse:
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
        DirectoryFileResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.upload_file_to_directory(
            directory_id="directory_id",
        )
        """
        _response = self._raw_client.upload_file_to_directory(
            directory_id,
            upload_file=upload_file,
            project_id=project_id,
            organization_id=organization_id,
            unique_id=unique_id,
            display_name=display_name,
            external_file_id=external_file_id,
            request_options=request_options,
        )
        return _response.data

    def get_directory_file(
        self,
        directory_id: str,
        directory_file_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DirectoryFileResponse:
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
        DirectoryFileResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.get_directory_file(
            directory_id="directory_id",
            directory_file_id="directory_file_id",
        )
        """
        _response = self._raw_client.get_directory_file(
            directory_id,
            directory_file_id,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

    def delete_directory_file(
        self,
        directory_id: str,
        directory_file_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.delete_directory_file(
            directory_id="directory_id",
            directory_file_id="directory_file_id",
        )
        """
        _response = self._raw_client.delete_directory_file(
            directory_id,
            directory_file_id,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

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
    ) -> DirectoryFileResponse:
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
        DirectoryFileResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.update_directory_file(
            directory_id="directory_id",
            directory_file_id="directory_file_id",
        )
        """
        _response = self._raw_client.update_directory_file(
            directory_id,
            directory_file_id,
            project_id=project_id,
            organization_id=organization_id,
            unique_id=unique_id,
            display_name=display_name,
            request_options=request_options,
        )
        return _response.data

    def list_split_jobs(
        self,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SplitJobQueryResponse:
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
        SplitJobQueryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.list_split_jobs()
        """
        _response = self._raw_client.list_split_jobs(
            project_id=project_id,
            organization_id=organization_id,
            page_size=page_size,
            page_token=page_token,
            request_options=request_options,
        )
        return _response.data

    def create_split_job(
        self,
        *,
        document_input: SplitDocumentInput,
        categories: typing.Sequence[SplitCategory],
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        splitting_strategy: typing.Optional[SplitStrategy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SplitJobResponse:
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
        SplitJobResponse
            Successful Response

        Examples
        --------
        from fern import FernApi, SplitCategory, SplitDocumentInput

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.create_split_job(
            document_input=SplitDocumentInput(
                type="type",
                value="value",
            ),
            categories=[
                SplitCategory(
                    name="name",
                )
            ],
        )
        """
        _response = self._raw_client.create_split_job(
            document_input=document_input,
            categories=categories,
            project_id=project_id,
            organization_id=organization_id,
            splitting_strategy=splitting_strategy,
            request_options=request_options,
        )
        return _response.data

    def get_split_job(
        self,
        split_job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SplitJobResponse:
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
        SplitJobResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.get_split_job(
            split_job_id="split_job_id",
        )
        """
        _response = self._raw_client.get_split_job(
            split_job_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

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
    ) -> BatchJobQueryResponse:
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
        BatchJobQueryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.list_batch_jobs()
        """
        _response = self._raw_client.list_batch_jobs(
            directory_id=directory_id,
            job_type=job_type,
            status=status,
            limit=limit,
            offset=offset,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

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
    ) -> BatchJobResponse:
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
        BatchJobResponse
            Successful Response

        Examples
        --------
        from fern import BatchParseJobRecordCreate, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.create_batch_job(
            job_config=BatchParseJobRecordCreate(),
        )
        """
        _response = self._raw_client.create_batch_job(
            job_config=job_config,
            project_id=project_id,
            organization_id=organization_id,
            temporal_namespace=temporal_namespace,
            directory_id=directory_id,
            item_ids=item_ids,
            page_size=page_size,
            continue_as_new_threshold=continue_as_new_threshold,
            request_options=request_options,
        )
        return _response.data

    def get_batch_job_status(
        self,
        job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchJobStatusResponse:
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
        BatchJobStatusResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.get_batch_job_status(
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_batch_job_status(
            job_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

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
    ) -> BatchItemListResponse:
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
        BatchItemListResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.list_batch_job_items(
            job_id="job_id",
        )
        """
        _response = self._raw_client.list_batch_job_items(
            job_id,
            status=status,
            limit=limit,
            offset=offset,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

    def cancel_batch_job(
        self,
        job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        temporal_namespace: typing.Optional[str] = None,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchJobCancelResponse:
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
        BatchJobCancelResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.cancel_batch_job(
            job_id="job_id",
        )
        """
        _response = self._raw_client.cancel_batch_job(
            job_id,
            project_id=project_id,
            organization_id=organization_id,
            temporal_namespace=temporal_namespace,
            reason=reason,
            request_options=request_options,
        )
        return _response.data

    def get_item_processing_results(
        self,
        item_id: str,
        *,
        job_type: typing.Optional[BatchJobType] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ItemProcessingResultsResponse:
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
        ItemProcessingResultsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.beta.get_item_processing_results(
            item_id="item_id",
        )
        """
        _response = self._raw_client.get_item_processing_results(
            item_id,
            job_type=job_type,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data


class AsyncBetaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBetaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBetaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBetaClient
        """
        return self._raw_client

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
    ) -> UsageMetricQueryResponse:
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
        UsageMetricQueryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.list_usage_metrics(
                organization_id="organization_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_usage_metrics(
            organization_id=organization_id,
            page_size=page_size,
            page_token=page_token,
            include_total=include_total,
            project_id=project_id,
            user_id=user_id,
            event_types=event_types,
            days=days,
            day_on_or_before=day_on_or_before,
            day_on_or_after=day_on_or_after,
            event_aggregation_type=event_aggregation_type,
            event_aggregation_key=event_aggregation_key,
            request_options=request_options,
        )
        return _response.data

    async def get_agent_data(
        self,
        item_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentData:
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
        AgentData
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.get_agent_data(
                item_id="item_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_agent_data(
            item_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    async def update_agent_data(
        self,
        item_id: str,
        *,
        data: typing.Dict[str, typing.Any],
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentData:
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
        AgentData
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.update_agent_data(
                item_id="item_id",
                data={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_agent_data(
            item_id, data=data, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    async def delete_agent_data(
        self,
        item_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, str]:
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
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.delete_agent_data(
                item_id="item_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_agent_data(
            item_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    async def create_agent_data(
        self,
        *,
        deployment_name: str,
        data: typing.Dict[str, typing.Any],
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        collection: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AgentData:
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
        AgentData
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.create_agent_data(
                deployment_name="deployment_name",
                data={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_agent_data(
            deployment_name=deployment_name,
            data=data,
            project_id=project_id,
            organization_id=organization_id,
            collection=collection,
            request_options=request_options,
        )
        return _response.data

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
    ) -> PaginatedResponseAgentData:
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
        PaginatedResponseAgentData
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.search_agent_data_api_v1beta_agent_data_search_post(
                deployment_name="deployment_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_agent_data_api_v1beta_agent_data_search_post(
            deployment_name=deployment_name,
            project_id=project_id,
            organization_id=organization_id,
            page_size=page_size,
            page_token=page_token,
            filter=filter,
            order_by=order_by,
            collection=collection,
            include_total=include_total,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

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
    ) -> PaginatedResponseAggregateGroup:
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
        PaginatedResponseAggregateGroup
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.aggregate_agent_data_api_v1beta_agent_data_aggregate_post(
                deployment_name="deployment_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.aggregate_agent_data_api_v1beta_agent_data_aggregate_post(
            deployment_name=deployment_name,
            project_id=project_id,
            organization_id=organization_id,
            page_size=page_size,
            page_token=page_token,
            filter=filter,
            order_by=order_by,
            collection=collection,
            group_by=group_by,
            count=count,
            first=first,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    async def delete_agent_data_by_query_api_v1beta_agent_data_delete_post(
        self,
        *,
        deployment_name: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        collection: typing.Optional[str] = OMIT,
        filter: typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeleteResponse:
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
        DeleteResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.delete_agent_data_by_query_api_v1beta_agent_data_delete_post(
                deployment_name="deployment_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_agent_data_by_query_api_v1beta_agent_data_delete_post(
            deployment_name=deployment_name,
            project_id=project_id,
            organization_id=organization_id,
            collection=collection,
            filter=filter,
            request_options=request_options,
        )
        return _response.data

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
    ) -> File:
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
        File
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.create_file(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_file(
            name=name,
            project_id=project_id,
            organization_id=organization_id,
            external_file_id=external_file_id,
            file_size=file_size,
            last_modified_at=last_modified_at,
            resource_info=resource_info,
            permission_info=permission_info,
            data_source_id=data_source_id,
            request_options=request_options,
        )
        return _response.data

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
    ) -> File:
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
        File
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.upsert_file(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upsert_file(
            name=name,
            project_id=project_id,
            organization_id=organization_id,
            external_file_id=external_file_id,
            file_size=file_size,
            last_modified_at=last_modified_at,
            resource_info=resource_info,
            permission_info=permission_info,
            data_source_id=data_source_id,
            request_options=request_options,
        )
        return _response.data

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
    ) -> FileQueryResponse:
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
        FileQueryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.query_files()


        asyncio.run(main())
        """
        _response = await self._raw_client.query_files(
            project_id=project_id,
            organization_id=organization_id,
            page_size=page_size,
            page_token=page_token,
            filter=filter,
            order_by=order_by,
            request_options=request_options,
        )
        return _response.data

    async def delete_file(
        self,
        file_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.delete_file(
                file_id="file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_file(
            file_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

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
    ) -> ParseConfigurationQueryResponse:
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
        ParseConfigurationQueryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.list_parse_configurations()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_parse_configurations(
            page_size=page_size,
            page_token=page_token,
            name=name,
            creator=creator,
            version=version,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ParseConfiguration:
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
        ParseConfiguration
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, LlamaParseParameters

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.create_parse_configuration(
                name="name",
                version="version",
                parameters=LlamaParseParameters(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_parse_configuration(
            name=name,
            version=version,
            parameters=parameters,
            project_id=project_id,
            organization_id=organization_id,
            source_type=source_type,
            source_id=source_id,
            creator=creator,
            request_options=request_options,
        )
        return _response.data

    async def get_parse_configuration(
        self,
        config_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParseConfiguration:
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
        ParseConfiguration
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.get_parse_configuration(
                config_id="config_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_parse_configuration(
            config_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    async def update_parse_configuration(
        self,
        config_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        parameters: typing.Optional[LlamaParseParameters] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParseConfiguration:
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
        ParseConfiguration
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.update_parse_configuration(
                config_id="config_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_parse_configuration(
            config_id,
            project_id=project_id,
            organization_id=organization_id,
            parameters=parameters,
            request_options=request_options,
        )
        return _response.data

    async def delete_parse_configuration(
        self,
        config_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.delete_parse_configuration(
                config_id="config_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_parse_configuration(
            config_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    async def list_spreadsheet_jobs(
        self,
        *,
        include_results: typing.Optional[bool] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedResponseSpreadsheetJob:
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
        PaginatedResponseSpreadsheetJob
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.list_spreadsheet_jobs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_spreadsheet_jobs(
            include_results=include_results,
            project_id=project_id,
            organization_id=organization_id,
            page_size=page_size,
            page_token=page_token,
            request_options=request_options,
        )
        return _response.data

    async def create_spreadsheet_job(
        self,
        *,
        file_id: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        config: typing.Optional[SpreadsheetParsingConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SpreadsheetJob:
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
        SpreadsheetJob
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.create_spreadsheet_job(
                file_id="file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_spreadsheet_job(
            file_id=file_id,
            project_id=project_id,
            organization_id=organization_id,
            config=config,
            request_options=request_options,
        )
        return _response.data

    async def get_spreadsheet_job(
        self,
        spreadsheet_job_id: str,
        *,
        include_results: typing.Optional[bool] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SpreadsheetJob:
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
        SpreadsheetJob
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.get_spreadsheet_job(
                spreadsheet_job_id="spreadsheet_job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_spreadsheet_job(
            spreadsheet_job_id,
            include_results=include_results,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

    async def delete_spreadsheet_job(
        self,
        spreadsheet_job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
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
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.delete_spreadsheet_job(
                spreadsheet_job_id="spreadsheet_job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_spreadsheet_job(
            spreadsheet_job_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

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
    ) -> PresignedUrl:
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
        PresignedUrl
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SpreadsheetResultType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.get_result_region(
                spreadsheet_job_id="spreadsheet_job_id",
                region_id="region_id",
                region_type=SpreadsheetResultType.TABLE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_result_region(
            spreadsheet_job_id,
            region_id,
            region_type,
            expires_at_seconds=expires_at_seconds,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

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
    ) -> DirectoryQueryResponse:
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
        DirectoryQueryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.list_directories()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_directories(
            project_id=project_id,
            organization_id=organization_id,
            name=name,
            data_source_id=data_source_id,
            include_deleted=include_deleted,
            page_size=page_size,
            page_token=page_token,
            request_options=request_options,
        )
        return _response.data

    async def create_directory(
        self,
        *,
        name: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        description: typing.Optional[str] = OMIT,
        data_source_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DirectoryResponse:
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
        DirectoryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.create_directory(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_directory(
            name=name,
            project_id=project_id,
            organization_id=organization_id,
            description=description,
            data_source_id=data_source_id,
            request_options=request_options,
        )
        return _response.data

    async def get_directory(
        self,
        directory_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DirectoryResponse:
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
        DirectoryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.get_directory(
                directory_id="directory_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_directory(
            directory_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    async def delete_directory(
        self,
        directory_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.delete_directory(
                directory_id="directory_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_directory(
            directory_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    async def update_directory(
        self,
        directory_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DirectoryResponse:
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
        DirectoryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.update_directory(
                directory_id="directory_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_directory(
            directory_id,
            project_id=project_id,
            organization_id=organization_id,
            name=name,
            description=description,
            request_options=request_options,
        )
        return _response.data

    async def create_directory_sync_job(
        self,
        *,
        directory_id: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DirectorySyncJobResponse:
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
        DirectorySyncJobResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.create_directory_sync_job(
                directory_id="directory_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_directory_sync_job(
            directory_id=directory_id,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

    async def get_directory_sync_job(
        self,
        job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DirectorySyncJobResponse:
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
        DirectorySyncJobResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.get_directory_sync_job(
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_directory_sync_job(
            job_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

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
    ) -> DirectoryFileQueryResponse:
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
        DirectoryFileQueryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.list_directory_files(
                directory_id="directory_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_directory_files(
            directory_id,
            project_id=project_id,
            organization_id=organization_id,
            display_name=display_name,
            display_name_contains=display_name_contains,
            unique_id=unique_id,
            file_id=file_id,
            include_deleted=include_deleted,
            page_size=page_size,
            page_token=page_token,
            request_options=request_options,
        )
        return _response.data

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
    ) -> DirectoryFileResponse:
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
        DirectoryFileResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.add_directory_file(
                directory_id="directory_id",
                file_id="file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_directory_file(
            directory_id,
            file_id=file_id,
            project_id=project_id,
            organization_id=organization_id,
            unique_id=unique_id,
            display_name=display_name,
            request_options=request_options,
        )
        return _response.data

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
    ) -> DirectoryFileResponse:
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
        DirectoryFileResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.upload_file_to_directory(
                directory_id="directory_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_file_to_directory(
            directory_id,
            upload_file=upload_file,
            project_id=project_id,
            organization_id=organization_id,
            unique_id=unique_id,
            display_name=display_name,
            external_file_id=external_file_id,
            request_options=request_options,
        )
        return _response.data

    async def get_directory_file(
        self,
        directory_id: str,
        directory_file_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DirectoryFileResponse:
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
        DirectoryFileResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.get_directory_file(
                directory_id="directory_id",
                directory_file_id="directory_file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_directory_file(
            directory_id,
            directory_file_id,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

    async def delete_directory_file(
        self,
        directory_id: str,
        directory_file_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.delete_directory_file(
                directory_id="directory_id",
                directory_file_id="directory_file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_directory_file(
            directory_id,
            directory_file_id,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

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
    ) -> DirectoryFileResponse:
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
        DirectoryFileResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.update_directory_file(
                directory_id="directory_id",
                directory_file_id="directory_file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_directory_file(
            directory_id,
            directory_file_id,
            project_id=project_id,
            organization_id=organization_id,
            unique_id=unique_id,
            display_name=display_name,
            request_options=request_options,
        )
        return _response.data

    async def list_split_jobs(
        self,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SplitJobQueryResponse:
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
        SplitJobQueryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.list_split_jobs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_split_jobs(
            project_id=project_id,
            organization_id=organization_id,
            page_size=page_size,
            page_token=page_token,
            request_options=request_options,
        )
        return _response.data

    async def create_split_job(
        self,
        *,
        document_input: SplitDocumentInput,
        categories: typing.Sequence[SplitCategory],
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        splitting_strategy: typing.Optional[SplitStrategy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SplitJobResponse:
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
        SplitJobResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SplitCategory, SplitDocumentInput

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.create_split_job(
                document_input=SplitDocumentInput(
                    type="type",
                    value="value",
                ),
                categories=[
                    SplitCategory(
                        name="name",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_split_job(
            document_input=document_input,
            categories=categories,
            project_id=project_id,
            organization_id=organization_id,
            splitting_strategy=splitting_strategy,
            request_options=request_options,
        )
        return _response.data

    async def get_split_job(
        self,
        split_job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SplitJobResponse:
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
        SplitJobResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.get_split_job(
                split_job_id="split_job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_split_job(
            split_job_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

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
    ) -> BatchJobQueryResponse:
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
        BatchJobQueryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.list_batch_jobs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_batch_jobs(
            directory_id=directory_id,
            job_type=job_type,
            status=status,
            limit=limit,
            offset=offset,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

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
    ) -> BatchJobResponse:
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
        BatchJobResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, BatchParseJobRecordCreate

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.create_batch_job(
                job_config=BatchParseJobRecordCreate(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_batch_job(
            job_config=job_config,
            project_id=project_id,
            organization_id=organization_id,
            temporal_namespace=temporal_namespace,
            directory_id=directory_id,
            item_ids=item_ids,
            page_size=page_size,
            continue_as_new_threshold=continue_as_new_threshold,
            request_options=request_options,
        )
        return _response.data

    async def get_batch_job_status(
        self,
        job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchJobStatusResponse:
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
        BatchJobStatusResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.get_batch_job_status(
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_batch_job_status(
            job_id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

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
    ) -> BatchItemListResponse:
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
        BatchItemListResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.list_batch_job_items(
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_batch_job_items(
            job_id,
            status=status,
            limit=limit,
            offset=offset,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

    async def cancel_batch_job(
        self,
        job_id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        temporal_namespace: typing.Optional[str] = None,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchJobCancelResponse:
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
        BatchJobCancelResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.cancel_batch_job(
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_batch_job(
            job_id,
            project_id=project_id,
            organization_id=organization_id,
            temporal_namespace=temporal_namespace,
            reason=reason,
            request_options=request_options,
        )
        return _response.data

    async def get_item_processing_results(
        self,
        item_id: str,
        *,
        job_type: typing.Optional[BatchJobType] = None,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ItemProcessingResultsResponse:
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
        ItemProcessingResultsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beta.get_item_processing_results(
                item_id="item_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_item_processing_results(
            item_id,
            job_type=job_type,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data
