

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
from ..errors.bad_request_error import BadRequestError
from ..errors.not_found_error import NotFoundError
from ..types.memories_list_v2request_filters import MemoriesListV2RequestFilters
from .types.memories_batch_delete_response import MemoriesBatchDeleteResponse
from .types.memories_batch_update_request_memories_item import MemoriesBatchUpdateRequestMemoriesItem
from .types.memories_batch_update_response import MemoriesBatchUpdateResponse
from .types.memories_create_response_item import MemoriesCreateResponseItem
from .types.memories_delete_response import MemoriesDeleteResponse
from .types.memories_history_list_response_item import MemoriesHistoryListResponseItem
from .types.memories_list_response_item import MemoriesListResponseItem
from .types.memories_list_v2response_item import MemoriesListV2ResponseItem
from .types.memories_read_response import MemoriesReadResponse
from .types.memories_search_create_response_item import MemoriesSearchCreateResponseItem
from .types.memories_search_v2response_item import MemoriesSearchV2ResponseItem
from .types.memories_update_response import MemoriesUpdateResponse
from .types.memory_input_custom_categories import MemoryInputCustomCategories
from .types.memory_input_metadata import MemoryInputMetadata
from .types.memory_search_input_metadata import MemorySearchInputMetadata
from .types.memory_search_input_v2filters import MemorySearchInputV2Filters
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawMemoriesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list(
        self,
        *,
        user_id: typing.Optional[str] = None,
        agent_id: typing.Optional[str] = None,
        app_id: typing.Optional[str] = None,
        run_id: typing.Optional[str] = None,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = None,
        categories: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        org_id: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        keywords: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[MemoriesListResponseItem]]:
        """
        Get all memories

        Parameters
        ----------
        user_id : typing.Optional[str]
            Filter memories by user ID

        agent_id : typing.Optional[str]
            Filter memories by agent ID

        app_id : typing.Optional[str]
            Filter memories by app ID

        run_id : typing.Optional[str]
            Filter memories by run ID

        metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Filter memories by metadata (JSON string)

        categories : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter memories by categories

        org_id : typing.Optional[str]
            Filter memories by organization ID.

        project_id : typing.Optional[str]
            Filter memories by project ID.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter memories by fields

        keywords : typing.Optional[str]
            Filter memories by keywords

        page : typing.Optional[int]
            Page number for pagination. Default: 1

        page_size : typing.Optional[int]
            Number of items per page. Default: 100

        start_date : typing.Optional[str]
            Filter memories by start date

        end_date : typing.Optional[str]
            Filter memories by end date

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[MemoriesListResponseItem]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/memories/",
            method="GET",
            params={
                "user_id": user_id,
                "agent_id": agent_id,
                "app_id": app_id,
                "run_id": run_id,
                "metadata": metadata,
                "categories": categories,
                "org_id": org_id,
                "project_id": project_id,
                "fields": fields,
                "keywords": keywords,
                "page": page,
                "page_size": page_size,
                "start_date": start_date,
                "end_date": end_date,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MemoriesListResponseItem],
                    parse_obj_as(
                        type_=typing.List[MemoriesListResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def create(
        self,
        *,
        messages: typing.Optional[typing.Sequence[typing.Dict[str, typing.Optional[str]]]] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        app_id: typing.Optional[str] = OMIT,
        run_id: typing.Optional[str] = OMIT,
        metadata: typing.Optional[MemoryInputMetadata] = OMIT,
        includes: typing.Optional[str] = OMIT,
        excludes: typing.Optional[str] = OMIT,
        infer: typing.Optional[bool] = OMIT,
        output_format: typing.Optional[str] = OMIT,
        custom_categories: typing.Optional[MemoryInputCustomCategories] = OMIT,
        custom_instructions: typing.Optional[str] = OMIT,
        immutable: typing.Optional[bool] = OMIT,
        expiration_date: typing.Optional[str] = OMIT,
        org_id: typing.Optional[str] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[MemoriesCreateResponseItem]]:
        """
        Add memories

        Parameters
        ----------
        messages : typing.Optional[typing.Sequence[typing.Dict[str, typing.Optional[str]]]]
            An array of message objects representing the content of the memory. Each message object typically contains 'role' and 'content' fields, where 'role' indicates the sender (e.g., 'user', 'assistant', 'system') and 'content' contains the actual message text. This structure allows for the representation of conversations or multi-part memories.

        agent_id : typing.Optional[str]
            The unique identifier of the agent associated with this memory.

        user_id : typing.Optional[str]
            The unique identifier of the user associated with this memory.

        app_id : typing.Optional[str]
            The unique identifier of the application associated with this memory.

        run_id : typing.Optional[str]
            The unique identifier of the run associated with this memory.

        metadata : typing.Optional[MemoryInputMetadata]
            Additional metadata associated with the memory, which can be used to store any additional information or context about the memory. Best practice for incorporating additional information is through metadata (e.g. location, time, ids, etc.). During retrieval, you can either use these metadata alongside the query to fetch relevant memories or retrieve memories based on the query first and then refine the results using metadata during post-processing.

        includes : typing.Optional[str]
            String to include the specific preferences in the memory.

        excludes : typing.Optional[str]
            String to exclude the specific preferences in the memory.

        infer : typing.Optional[bool]
            Wether to infer the memories or directly store the messages.

        output_format : typing.Optional[str]
            It two output formats: `v1.0` (default) and `v1.1`. We recommend using `v1.1` as `v1.0` will be deprecated soon.

        custom_categories : typing.Optional[MemoryInputCustomCategories]
            A list of categories with category name and it's description.

        custom_instructions : typing.Optional[str]
            Defines project-specific guidelines for handling and organizing memories. When set at the project level, they apply to all new memories in that project.

        immutable : typing.Optional[bool]
            Whether the memory is immutable.

        expiration_date : typing.Optional[str]
            The date and time when the memory will expire. Format: YYYY-MM-DD

        org_id : typing.Optional[str]
            The unique identifier of the organization associated with this memory.

        project_id : typing.Optional[str]
            The unique identifier of the project associated with this memory.

        version : typing.Optional[str]
            The version of the memory to use. The default version is v1, which is deprecated. We recommend using v2 for new applications.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[MemoriesCreateResponseItem]]
            Successful memory creation
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/memories/",
            method="POST",
            json={
                "messages": messages,
                "agent_id": agent_id,
                "user_id": user_id,
                "app_id": app_id,
                "run_id": run_id,
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=typing.Optional[MemoryInputMetadata], direction="write"
                ),
                "includes": includes,
                "excludes": excludes,
                "infer": infer,
                "output_format": output_format,
                "custom_categories": convert_and_respect_annotation_metadata(
                    object_=custom_categories,
                    annotation=typing.Optional[MemoryInputCustomCategories],
                    direction="write",
                ),
                "custom_instructions": custom_instructions,
                "immutable": immutable,
                "expiration_date": expiration_date,
                "org_id": org_id,
                "project_id": project_id,
                "version": version,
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
                    typing.List[MemoriesCreateResponseItem],
                    parse_obj_as(
                        type_=typing.List[MemoriesCreateResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def delete(
        self, memory_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MemoriesDeleteResponse]:
        """
        Get or Update or delete a memory.

        Parameters
        ----------
        memory_id : str
            The unique identifier of the memory to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MemoriesDeleteResponse]
            Successful deletion of memory
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/memories/{encode_path_param(memory_id)}/",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MemoriesDeleteResponse,
                    parse_obj_as(
                        type_=MemoriesDeleteResponse,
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

    def list_v2(
        self,
        *,
        filters: typing.Optional[MemoriesListV2RequestFilters] = None,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        org_id: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[MemoriesListV2ResponseItem]]:
        """
        Get all memories

        Parameters
        ----------
        filters : typing.Optional[MemoriesListV2RequestFilters]
            Filters to apply to the memories. Available fields are: user_id, agent_id, app_id, run_id, created_at, updated_at, categories, keywords. Supports logical operators (AND, OR) and comparison operators (in, gte, lte, gt, lt, ne, contains, icontains)

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of field names to include in the response. If not provided, all fields will be returned.

        org_id : typing.Optional[str]
            Filter memories by organization ID.

        project_id : typing.Optional[str]
            Filter memories by project ID.

        page : typing.Optional[int]
            Page number for pagination. Default: 1

        page_size : typing.Optional[int]
            Number of items per page. Default: 100

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[MemoriesListV2ResponseItem]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/memories/",
            method="POST",
            params={
                "filters": convert_and_respect_annotation_metadata(
                    object_=filters, annotation=MemoriesListV2RequestFilters, direction="write"
                ),
                "fields": fields,
                "org_id": org_id,
                "project_id": project_id,
                "page": page,
                "page_size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MemoriesListV2ResponseItem],
                    parse_obj_as(
                        type_=typing.List[MemoriesListV2ResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def events_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/memories/events/",
            method="GET",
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

    def search_create(
        self,
        *,
        query: str,
        agent_id: typing.Optional[str] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        app_id: typing.Optional[str] = OMIT,
        run_id: typing.Optional[str] = OMIT,
        metadata: typing.Optional[MemorySearchInputMetadata] = OMIT,
        top_k: typing.Optional[int] = OMIT,
        fields: typing.Optional[typing.Sequence[str]] = OMIT,
        rerank: typing.Optional[bool] = OMIT,
        keyword_search: typing.Optional[bool] = OMIT,
        output_format: typing.Optional[str] = OMIT,
        org_id: typing.Optional[str] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        filter_memories: typing.Optional[bool] = OMIT,
        categories: typing.Optional[typing.Sequence[str]] = OMIT,
        only_metadata_based_search: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[MemoriesSearchCreateResponseItem]]:
        """
        Perform a semantic search on memories.

        Parameters
        ----------
        query : str
            The query to search for in the memory.

        agent_id : typing.Optional[str]
            The agent ID associated with the memory.

        user_id : typing.Optional[str]
            The user ID associated with the memory.

        app_id : typing.Optional[str]
            The app ID associated with the memory.

        run_id : typing.Optional[str]
            The run ID associated with the memory.

        metadata : typing.Optional[MemorySearchInputMetadata]
            Additional metadata associated with the memory.

        top_k : typing.Optional[int]
            The number of top results to return.

        fields : typing.Optional[typing.Sequence[str]]
            A list of field names to include in the response. If not provided, all fields will be returned.

        rerank : typing.Optional[bool]
            Whether to rerank the memories.

        keyword_search : typing.Optional[bool]
            Whether to search for memories based on keywords.

        output_format : typing.Optional[str]
            The search method supports two output formats: `v1.0` (default) and `v1.1`. We recommend using `v1.1` as `v1.0` will be deprecated soon.

        org_id : typing.Optional[str]
            The unique identifier of the organization associated with the memory.

        project_id : typing.Optional[str]
            The unique identifier of the project associated with the memory.

        filter_memories : typing.Optional[bool]
            Whether to properly filter the memories according to the input.

        categories : typing.Optional[typing.Sequence[str]]
            A list of categories to filter the memories by.

        only_metadata_based_search : typing.Optional[bool]
            Whether to only search for memories based on metadata.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[MemoriesSearchCreateResponseItem]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/memories/search/",
            method="POST",
            json={
                "query": query,
                "agent_id": agent_id,
                "user_id": user_id,
                "app_id": app_id,
                "run_id": run_id,
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=typing.Optional[MemorySearchInputMetadata], direction="write"
                ),
                "top_k": top_k,
                "fields": fields,
                "rerank": rerank,
                "keyword_search": keyword_search,
                "output_format": output_format,
                "org_id": org_id,
                "project_id": project_id,
                "filter_memories": filter_memories,
                "categories": categories,
                "only_metadata_based_search": only_metadata_based_search,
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
                    typing.List[MemoriesSearchCreateResponseItem],
                    parse_obj_as(
                        type_=typing.List[MemoriesSearchCreateResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def search_v2(
        self,
        *,
        query: str,
        filters: MemorySearchInputV2Filters,
        top_k: typing.Optional[int] = OMIT,
        fields: typing.Optional[typing.Sequence[str]] = OMIT,
        rerank: typing.Optional[bool] = OMIT,
        keyword_search: typing.Optional[bool] = OMIT,
        filter_memories: typing.Optional[bool] = OMIT,
        threshold: typing.Optional[float] = OMIT,
        org_id: typing.Optional[str] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[MemoriesSearchV2ResponseItem]]:
        """
        Search memories based on a query and filters.

        Parameters
        ----------
        query : str
            The query to search for in the memory.

        filters : MemorySearchInputV2Filters
            A dictionary of filters to apply to the search. Available fields are: user_id, agent_id, app_id, run_id, created_at, updated_at, categories, keywords. Supports logical operators (AND, OR) and comparison operators (in, gte, lte, gt, lt, ne, contains, icontains).

        top_k : typing.Optional[int]
            The number of top results to return.

        fields : typing.Optional[typing.Sequence[str]]
            A list of field names to include in the response. If not provided, all fields will be returned.

        rerank : typing.Optional[bool]
            Whether to rerank the memories.

        keyword_search : typing.Optional[bool]
            Whether to search for memories based on keywords.

        filter_memories : typing.Optional[bool]
            Whether to filter the memories.

        threshold : typing.Optional[float]
            The minimum similarity threshold for returned results.

        org_id : typing.Optional[str]
            The unique identifier of the organization associated with the memory.

        project_id : typing.Optional[str]
            The unique identifier of the project associated with the memory.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[MemoriesSearchV2ResponseItem]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/memories/search/",
            method="POST",
            json={
                "query": query,
                "filters": convert_and_respect_annotation_metadata(
                    object_=filters, annotation=MemorySearchInputV2Filters, direction="write"
                ),
                "top_k": top_k,
                "fields": fields,
                "rerank": rerank,
                "keyword_search": keyword_search,
                "filter_memories": filter_memories,
                "threshold": threshold,
                "org_id": org_id,
                "project_id": project_id,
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
                    typing.List[MemoriesSearchV2ResponseItem],
                    parse_obj_as(
                        type_=typing.List[MemoriesSearchV2ResponseItem],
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

    def read(
        self, memory_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MemoriesReadResponse]:
        """
        Get a memory.

        Parameters
        ----------
        memory_id : str
            The unique identifier of the memory to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MemoriesReadResponse]
            Successfully retrieved the memory
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/memories/{encode_path_param(memory_id)}/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MemoriesReadResponse,
                    parse_obj_as(
                        type_=MemoriesReadResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def update(
        self,
        memory_id: str,
        *,
        text: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MemoriesUpdateResponse]:
        """
        Get or Update or delete a memory.

        Parameters
        ----------
        memory_id : str
            The unique identifier of the memory to retrieve

        text : typing.Optional[str]
            The updated text content of the memory

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MemoriesUpdateResponse]
            Successfully updated memory
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/memories/{encode_path_param(memory_id)}/",
            method="PUT",
            json={
                "text": text,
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
                    MemoriesUpdateResponse,
                    parse_obj_as(
                        type_=MemoriesUpdateResponse,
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

    def history_list(
        self, memory_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[MemoriesHistoryListResponseItem]]:
        """
        Retrieve the history of a memory.

        Parameters
        ----------
        memory_id : str
            The unique identifier of the memory to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[MemoriesHistoryListResponseItem]]
            Successfully retrieved the memory history
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/memories/{encode_path_param(memory_id)}/history/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MemoriesHistoryListResponseItem],
                    parse_obj_as(
                        type_=typing.List[MemoriesHistoryListResponseItem],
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

    def batch_update(
        self,
        *,
        memories: typing.Sequence[MemoriesBatchUpdateRequestMemoriesItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MemoriesBatchUpdateResponse]:
        """
        Batch update multiple memories (up to 1000) in a single API call.

        Parameters
        ----------
        memories : typing.Sequence[MemoriesBatchUpdateRequestMemoriesItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MemoriesBatchUpdateResponse]
            Successfully updated memories
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/batch/",
            method="PUT",
            json={
                "memories": convert_and_respect_annotation_metadata(
                    object_=memories,
                    annotation=typing.Sequence[MemoriesBatchUpdateRequestMemoriesItem],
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
                    MemoriesBatchUpdateResponse,
                    parse_obj_as(
                        type_=MemoriesBatchUpdateResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def batch_delete(
        self, *, memory_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MemoriesBatchDeleteResponse]:
        """
        Batch delete multiple memories (up to 1000) in a single API call.

        Parameters
        ----------
        memory_ids : typing.Sequence[str]
            Array of memory IDs to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MemoriesBatchDeleteResponse]
            Successfully deleted memories
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/batch/",
            method="DELETE",
            json={
                "memory_ids": memory_ids,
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
                    MemoriesBatchDeleteResponse,
                    parse_obj_as(
                        type_=MemoriesBatchDeleteResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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


class AsyncRawMemoriesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list(
        self,
        *,
        user_id: typing.Optional[str] = None,
        agent_id: typing.Optional[str] = None,
        app_id: typing.Optional[str] = None,
        run_id: typing.Optional[str] = None,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = None,
        categories: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        org_id: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        keywords: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[MemoriesListResponseItem]]:
        """
        Get all memories

        Parameters
        ----------
        user_id : typing.Optional[str]
            Filter memories by user ID

        agent_id : typing.Optional[str]
            Filter memories by agent ID

        app_id : typing.Optional[str]
            Filter memories by app ID

        run_id : typing.Optional[str]
            Filter memories by run ID

        metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Filter memories by metadata (JSON string)

        categories : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter memories by categories

        org_id : typing.Optional[str]
            Filter memories by organization ID.

        project_id : typing.Optional[str]
            Filter memories by project ID.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter memories by fields

        keywords : typing.Optional[str]
            Filter memories by keywords

        page : typing.Optional[int]
            Page number for pagination. Default: 1

        page_size : typing.Optional[int]
            Number of items per page. Default: 100

        start_date : typing.Optional[str]
            Filter memories by start date

        end_date : typing.Optional[str]
            Filter memories by end date

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[MemoriesListResponseItem]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/memories/",
            method="GET",
            params={
                "user_id": user_id,
                "agent_id": agent_id,
                "app_id": app_id,
                "run_id": run_id,
                "metadata": metadata,
                "categories": categories,
                "org_id": org_id,
                "project_id": project_id,
                "fields": fields,
                "keywords": keywords,
                "page": page,
                "page_size": page_size,
                "start_date": start_date,
                "end_date": end_date,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MemoriesListResponseItem],
                    parse_obj_as(
                        type_=typing.List[MemoriesListResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def create(
        self,
        *,
        messages: typing.Optional[typing.Sequence[typing.Dict[str, typing.Optional[str]]]] = OMIT,
        agent_id: typing.Optional[str] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        app_id: typing.Optional[str] = OMIT,
        run_id: typing.Optional[str] = OMIT,
        metadata: typing.Optional[MemoryInputMetadata] = OMIT,
        includes: typing.Optional[str] = OMIT,
        excludes: typing.Optional[str] = OMIT,
        infer: typing.Optional[bool] = OMIT,
        output_format: typing.Optional[str] = OMIT,
        custom_categories: typing.Optional[MemoryInputCustomCategories] = OMIT,
        custom_instructions: typing.Optional[str] = OMIT,
        immutable: typing.Optional[bool] = OMIT,
        expiration_date: typing.Optional[str] = OMIT,
        org_id: typing.Optional[str] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[MemoriesCreateResponseItem]]:
        """
        Add memories

        Parameters
        ----------
        messages : typing.Optional[typing.Sequence[typing.Dict[str, typing.Optional[str]]]]
            An array of message objects representing the content of the memory. Each message object typically contains 'role' and 'content' fields, where 'role' indicates the sender (e.g., 'user', 'assistant', 'system') and 'content' contains the actual message text. This structure allows for the representation of conversations or multi-part memories.

        agent_id : typing.Optional[str]
            The unique identifier of the agent associated with this memory.

        user_id : typing.Optional[str]
            The unique identifier of the user associated with this memory.

        app_id : typing.Optional[str]
            The unique identifier of the application associated with this memory.

        run_id : typing.Optional[str]
            The unique identifier of the run associated with this memory.

        metadata : typing.Optional[MemoryInputMetadata]
            Additional metadata associated with the memory, which can be used to store any additional information or context about the memory. Best practice for incorporating additional information is through metadata (e.g. location, time, ids, etc.). During retrieval, you can either use these metadata alongside the query to fetch relevant memories or retrieve memories based on the query first and then refine the results using metadata during post-processing.

        includes : typing.Optional[str]
            String to include the specific preferences in the memory.

        excludes : typing.Optional[str]
            String to exclude the specific preferences in the memory.

        infer : typing.Optional[bool]
            Wether to infer the memories or directly store the messages.

        output_format : typing.Optional[str]
            It two output formats: `v1.0` (default) and `v1.1`. We recommend using `v1.1` as `v1.0` will be deprecated soon.

        custom_categories : typing.Optional[MemoryInputCustomCategories]
            A list of categories with category name and it's description.

        custom_instructions : typing.Optional[str]
            Defines project-specific guidelines for handling and organizing memories. When set at the project level, they apply to all new memories in that project.

        immutable : typing.Optional[bool]
            Whether the memory is immutable.

        expiration_date : typing.Optional[str]
            The date and time when the memory will expire. Format: YYYY-MM-DD

        org_id : typing.Optional[str]
            The unique identifier of the organization associated with this memory.

        project_id : typing.Optional[str]
            The unique identifier of the project associated with this memory.

        version : typing.Optional[str]
            The version of the memory to use. The default version is v1, which is deprecated. We recommend using v2 for new applications.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[MemoriesCreateResponseItem]]
            Successful memory creation
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/memories/",
            method="POST",
            json={
                "messages": messages,
                "agent_id": agent_id,
                "user_id": user_id,
                "app_id": app_id,
                "run_id": run_id,
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=typing.Optional[MemoryInputMetadata], direction="write"
                ),
                "includes": includes,
                "excludes": excludes,
                "infer": infer,
                "output_format": output_format,
                "custom_categories": convert_and_respect_annotation_metadata(
                    object_=custom_categories,
                    annotation=typing.Optional[MemoryInputCustomCategories],
                    direction="write",
                ),
                "custom_instructions": custom_instructions,
                "immutable": immutable,
                "expiration_date": expiration_date,
                "org_id": org_id,
                "project_id": project_id,
                "version": version,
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
                    typing.List[MemoriesCreateResponseItem],
                    parse_obj_as(
                        type_=typing.List[MemoriesCreateResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def delete(
        self, memory_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MemoriesDeleteResponse]:
        """
        Get or Update or delete a memory.

        Parameters
        ----------
        memory_id : str
            The unique identifier of the memory to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MemoriesDeleteResponse]
            Successful deletion of memory
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/memories/{encode_path_param(memory_id)}/",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MemoriesDeleteResponse,
                    parse_obj_as(
                        type_=MemoriesDeleteResponse,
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

    async def list_v2(
        self,
        *,
        filters: typing.Optional[MemoriesListV2RequestFilters] = None,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        org_id: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[MemoriesListV2ResponseItem]]:
        """
        Get all memories

        Parameters
        ----------
        filters : typing.Optional[MemoriesListV2RequestFilters]
            Filters to apply to the memories. Available fields are: user_id, agent_id, app_id, run_id, created_at, updated_at, categories, keywords. Supports logical operators (AND, OR) and comparison operators (in, gte, lte, gt, lt, ne, contains, icontains)

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of field names to include in the response. If not provided, all fields will be returned.

        org_id : typing.Optional[str]
            Filter memories by organization ID.

        project_id : typing.Optional[str]
            Filter memories by project ID.

        page : typing.Optional[int]
            Page number for pagination. Default: 1

        page_size : typing.Optional[int]
            Number of items per page. Default: 100

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[MemoriesListV2ResponseItem]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/memories/",
            method="POST",
            params={
                "filters": convert_and_respect_annotation_metadata(
                    object_=filters, annotation=MemoriesListV2RequestFilters, direction="write"
                ),
                "fields": fields,
                "org_id": org_id,
                "project_id": project_id,
                "page": page,
                "page_size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MemoriesListV2ResponseItem],
                    parse_obj_as(
                        type_=typing.List[MemoriesListV2ResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def events_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/memories/events/",
            method="GET",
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

    async def search_create(
        self,
        *,
        query: str,
        agent_id: typing.Optional[str] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        app_id: typing.Optional[str] = OMIT,
        run_id: typing.Optional[str] = OMIT,
        metadata: typing.Optional[MemorySearchInputMetadata] = OMIT,
        top_k: typing.Optional[int] = OMIT,
        fields: typing.Optional[typing.Sequence[str]] = OMIT,
        rerank: typing.Optional[bool] = OMIT,
        keyword_search: typing.Optional[bool] = OMIT,
        output_format: typing.Optional[str] = OMIT,
        org_id: typing.Optional[str] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        filter_memories: typing.Optional[bool] = OMIT,
        categories: typing.Optional[typing.Sequence[str]] = OMIT,
        only_metadata_based_search: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[MemoriesSearchCreateResponseItem]]:
        """
        Perform a semantic search on memories.

        Parameters
        ----------
        query : str
            The query to search for in the memory.

        agent_id : typing.Optional[str]
            The agent ID associated with the memory.

        user_id : typing.Optional[str]
            The user ID associated with the memory.

        app_id : typing.Optional[str]
            The app ID associated with the memory.

        run_id : typing.Optional[str]
            The run ID associated with the memory.

        metadata : typing.Optional[MemorySearchInputMetadata]
            Additional metadata associated with the memory.

        top_k : typing.Optional[int]
            The number of top results to return.

        fields : typing.Optional[typing.Sequence[str]]
            A list of field names to include in the response. If not provided, all fields will be returned.

        rerank : typing.Optional[bool]
            Whether to rerank the memories.

        keyword_search : typing.Optional[bool]
            Whether to search for memories based on keywords.

        output_format : typing.Optional[str]
            The search method supports two output formats: `v1.0` (default) and `v1.1`. We recommend using `v1.1` as `v1.0` will be deprecated soon.

        org_id : typing.Optional[str]
            The unique identifier of the organization associated with the memory.

        project_id : typing.Optional[str]
            The unique identifier of the project associated with the memory.

        filter_memories : typing.Optional[bool]
            Whether to properly filter the memories according to the input.

        categories : typing.Optional[typing.Sequence[str]]
            A list of categories to filter the memories by.

        only_metadata_based_search : typing.Optional[bool]
            Whether to only search for memories based on metadata.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[MemoriesSearchCreateResponseItem]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/memories/search/",
            method="POST",
            json={
                "query": query,
                "agent_id": agent_id,
                "user_id": user_id,
                "app_id": app_id,
                "run_id": run_id,
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=typing.Optional[MemorySearchInputMetadata], direction="write"
                ),
                "top_k": top_k,
                "fields": fields,
                "rerank": rerank,
                "keyword_search": keyword_search,
                "output_format": output_format,
                "org_id": org_id,
                "project_id": project_id,
                "filter_memories": filter_memories,
                "categories": categories,
                "only_metadata_based_search": only_metadata_based_search,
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
                    typing.List[MemoriesSearchCreateResponseItem],
                    parse_obj_as(
                        type_=typing.List[MemoriesSearchCreateResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def search_v2(
        self,
        *,
        query: str,
        filters: MemorySearchInputV2Filters,
        top_k: typing.Optional[int] = OMIT,
        fields: typing.Optional[typing.Sequence[str]] = OMIT,
        rerank: typing.Optional[bool] = OMIT,
        keyword_search: typing.Optional[bool] = OMIT,
        filter_memories: typing.Optional[bool] = OMIT,
        threshold: typing.Optional[float] = OMIT,
        org_id: typing.Optional[str] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[MemoriesSearchV2ResponseItem]]:
        """
        Search memories based on a query and filters.

        Parameters
        ----------
        query : str
            The query to search for in the memory.

        filters : MemorySearchInputV2Filters
            A dictionary of filters to apply to the search. Available fields are: user_id, agent_id, app_id, run_id, created_at, updated_at, categories, keywords. Supports logical operators (AND, OR) and comparison operators (in, gte, lte, gt, lt, ne, contains, icontains).

        top_k : typing.Optional[int]
            The number of top results to return.

        fields : typing.Optional[typing.Sequence[str]]
            A list of field names to include in the response. If not provided, all fields will be returned.

        rerank : typing.Optional[bool]
            Whether to rerank the memories.

        keyword_search : typing.Optional[bool]
            Whether to search for memories based on keywords.

        filter_memories : typing.Optional[bool]
            Whether to filter the memories.

        threshold : typing.Optional[float]
            The minimum similarity threshold for returned results.

        org_id : typing.Optional[str]
            The unique identifier of the organization associated with the memory.

        project_id : typing.Optional[str]
            The unique identifier of the project associated with the memory.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[MemoriesSearchV2ResponseItem]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/memories/search/",
            method="POST",
            json={
                "query": query,
                "filters": convert_and_respect_annotation_metadata(
                    object_=filters, annotation=MemorySearchInputV2Filters, direction="write"
                ),
                "top_k": top_k,
                "fields": fields,
                "rerank": rerank,
                "keyword_search": keyword_search,
                "filter_memories": filter_memories,
                "threshold": threshold,
                "org_id": org_id,
                "project_id": project_id,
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
                    typing.List[MemoriesSearchV2ResponseItem],
                    parse_obj_as(
                        type_=typing.List[MemoriesSearchV2ResponseItem],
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

    async def read(
        self, memory_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MemoriesReadResponse]:
        """
        Get a memory.

        Parameters
        ----------
        memory_id : str
            The unique identifier of the memory to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MemoriesReadResponse]
            Successfully retrieved the memory
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/memories/{encode_path_param(memory_id)}/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MemoriesReadResponse,
                    parse_obj_as(
                        type_=MemoriesReadResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def update(
        self,
        memory_id: str,
        *,
        text: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MemoriesUpdateResponse]:
        """
        Get or Update or delete a memory.

        Parameters
        ----------
        memory_id : str
            The unique identifier of the memory to retrieve

        text : typing.Optional[str]
            The updated text content of the memory

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MemoriesUpdateResponse]
            Successfully updated memory
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/memories/{encode_path_param(memory_id)}/",
            method="PUT",
            json={
                "text": text,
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
                    MemoriesUpdateResponse,
                    parse_obj_as(
                        type_=MemoriesUpdateResponse,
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

    async def history_list(
        self, memory_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[MemoriesHistoryListResponseItem]]:
        """
        Retrieve the history of a memory.

        Parameters
        ----------
        memory_id : str
            The unique identifier of the memory to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[MemoriesHistoryListResponseItem]]
            Successfully retrieved the memory history
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/memories/{encode_path_param(memory_id)}/history/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MemoriesHistoryListResponseItem],
                    parse_obj_as(
                        type_=typing.List[MemoriesHistoryListResponseItem],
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

    async def batch_update(
        self,
        *,
        memories: typing.Sequence[MemoriesBatchUpdateRequestMemoriesItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MemoriesBatchUpdateResponse]:
        """
        Batch update multiple memories (up to 1000) in a single API call.

        Parameters
        ----------
        memories : typing.Sequence[MemoriesBatchUpdateRequestMemoriesItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MemoriesBatchUpdateResponse]
            Successfully updated memories
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/batch/",
            method="PUT",
            json={
                "memories": convert_and_respect_annotation_metadata(
                    object_=memories,
                    annotation=typing.Sequence[MemoriesBatchUpdateRequestMemoriesItem],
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
                    MemoriesBatchUpdateResponse,
                    parse_obj_as(
                        type_=MemoriesBatchUpdateResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def batch_delete(
        self, *, memory_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MemoriesBatchDeleteResponse]:
        """
        Batch delete multiple memories (up to 1000) in a single API call.

        Parameters
        ----------
        memory_ids : typing.Sequence[str]
            Array of memory IDs to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MemoriesBatchDeleteResponse]
            Successfully deleted memories
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/batch/",
            method="DELETE",
            json={
                "memory_ids": memory_ids,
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
                    MemoriesBatchDeleteResponse,
                    parse_obj_as(
                        type_=MemoriesBatchDeleteResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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
