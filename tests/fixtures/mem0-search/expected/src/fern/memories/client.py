

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.memories_list_v2request_filters import MemoriesListV2RequestFilters
from .raw_client import AsyncRawMemoriesClient, RawMemoriesClient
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


OMIT = typing.cast(typing.Any, ...)


class MemoriesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMemoriesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMemoriesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMemoriesClient
        """
        return self._raw_client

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
    ) -> typing.List[MemoriesListResponseItem]:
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
        typing.List[MemoriesListResponseItem]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.memories.list()
        """
        _response = self._raw_client.list(
            user_id=user_id,
            agent_id=agent_id,
            app_id=app_id,
            run_id=run_id,
            metadata=metadata,
            categories=categories,
            org_id=org_id,
            project_id=project_id,
            fields=fields,
            keywords=keywords,
            page=page,
            page_size=page_size,
            start_date=start_date,
            end_date=end_date,
            request_options=request_options,
        )
        return _response.data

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
    ) -> typing.List[MemoriesCreateResponseItem]:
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
        typing.List[MemoriesCreateResponseItem]
            Successful memory creation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.memories.create()
        """
        _response = self._raw_client.create(
            messages=messages,
            agent_id=agent_id,
            user_id=user_id,
            app_id=app_id,
            run_id=run_id,
            metadata=metadata,
            includes=includes,
            excludes=excludes,
            infer=infer,
            output_format=output_format,
            custom_categories=custom_categories,
            custom_instructions=custom_instructions,
            immutable=immutable,
            expiration_date=expiration_date,
            org_id=org_id,
            project_id=project_id,
            version=version,
            request_options=request_options,
        )
        return _response.data

    def delete(
        self, memory_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MemoriesDeleteResponse:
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
        MemoriesDeleteResponse
            Successful deletion of memory

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.memories.delete(
            memory_id="memory_id",
        )
        """
        _response = self._raw_client.delete(memory_id, request_options=request_options)
        return _response.data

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
    ) -> typing.List[MemoriesListV2ResponseItem]:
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
        typing.List[MemoriesListV2ResponseItem]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.memories.list_v2()
        """
        _response = self._raw_client.list_v2(
            filters=filters,
            fields=fields,
            org_id=org_id,
            project_id=project_id,
            page=page,
            page_size=page_size,
            request_options=request_options,
        )
        return _response.data

    def events_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.memories.events_list()
        """
        _response = self._raw_client.events_list(request_options=request_options)
        return _response.data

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
    ) -> typing.List[MemoriesSearchCreateResponseItem]:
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
        typing.List[MemoriesSearchCreateResponseItem]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.memories.search_create(
            query="query",
        )
        """
        _response = self._raw_client.search_create(
            query=query,
            agent_id=agent_id,
            user_id=user_id,
            app_id=app_id,
            run_id=run_id,
            metadata=metadata,
            top_k=top_k,
            fields=fields,
            rerank=rerank,
            keyword_search=keyword_search,
            output_format=output_format,
            org_id=org_id,
            project_id=project_id,
            filter_memories=filter_memories,
            categories=categories,
            only_metadata_based_search=only_metadata_based_search,
            request_options=request_options,
        )
        return _response.data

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
    ) -> typing.List[MemoriesSearchV2ResponseItem]:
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
        typing.List[MemoriesSearchV2ResponseItem]


        Examples
        --------
        from fern.memories import MemorySearchInputV2Filters

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.memories.search_v2(
            query="query",
            filters=MemorySearchInputV2Filters(),
        )
        """
        _response = self._raw_client.search_v2(
            query=query,
            filters=filters,
            top_k=top_k,
            fields=fields,
            rerank=rerank,
            keyword_search=keyword_search,
            filter_memories=filter_memories,
            threshold=threshold,
            org_id=org_id,
            project_id=project_id,
            request_options=request_options,
        )
        return _response.data

    def read(self, memory_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> MemoriesReadResponse:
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
        MemoriesReadResponse
            Successfully retrieved the memory

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.memories.read(
            memory_id="memory_id",
        )
        """
        _response = self._raw_client.read(memory_id, request_options=request_options)
        return _response.data

    def update(
        self,
        memory_id: str,
        *,
        text: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemoriesUpdateResponse:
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
        MemoriesUpdateResponse
            Successfully updated memory

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.memories.update(
            memory_id="memory_id",
        )
        """
        _response = self._raw_client.update(memory_id, text=text, request_options=request_options)
        return _response.data

    def history_list(
        self, memory_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MemoriesHistoryListResponseItem]:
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
        typing.List[MemoriesHistoryListResponseItem]
            Successfully retrieved the memory history

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.memories.history_list(
            memory_id="memory_id",
        )
        """
        _response = self._raw_client.history_list(memory_id, request_options=request_options)
        return _response.data

    def batch_update(
        self,
        *,
        memories: typing.Sequence[MemoriesBatchUpdateRequestMemoriesItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemoriesBatchUpdateResponse:
        """
        Batch update multiple memories (up to 1000) in a single API call.

        Parameters
        ----------
        memories : typing.Sequence[MemoriesBatchUpdateRequestMemoriesItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemoriesBatchUpdateResponse
            Successfully updated memories

        Examples
        --------
        from fern.memories import MemoriesBatchUpdateRequestMemoriesItem

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.memories.batch_update(
            memories=[
                MemoriesBatchUpdateRequestMemoriesItem(
                    memory_id="memory_id",
                    text="text",
                )
            ],
        )
        """
        _response = self._raw_client.batch_update(memories=memories, request_options=request_options)
        return _response.data

    def batch_delete(
        self, *, memory_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> MemoriesBatchDeleteResponse:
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
        MemoriesBatchDeleteResponse
            Successfully deleted memories

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.memories.batch_delete(
            memory_ids=["memory_ids"],
        )
        """
        _response = self._raw_client.batch_delete(memory_ids=memory_ids, request_options=request_options)
        return _response.data


class AsyncMemoriesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMemoriesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMemoriesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMemoriesClient
        """
        return self._raw_client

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
    ) -> typing.List[MemoriesListResponseItem]:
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
        typing.List[MemoriesListResponseItem]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.memories.list()


        asyncio.run(main())
        """
        _response = await self._raw_client.list(
            user_id=user_id,
            agent_id=agent_id,
            app_id=app_id,
            run_id=run_id,
            metadata=metadata,
            categories=categories,
            org_id=org_id,
            project_id=project_id,
            fields=fields,
            keywords=keywords,
            page=page,
            page_size=page_size,
            start_date=start_date,
            end_date=end_date,
            request_options=request_options,
        )
        return _response.data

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
    ) -> typing.List[MemoriesCreateResponseItem]:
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
        typing.List[MemoriesCreateResponseItem]
            Successful memory creation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.memories.create()


        asyncio.run(main())
        """
        _response = await self._raw_client.create(
            messages=messages,
            agent_id=agent_id,
            user_id=user_id,
            app_id=app_id,
            run_id=run_id,
            metadata=metadata,
            includes=includes,
            excludes=excludes,
            infer=infer,
            output_format=output_format,
            custom_categories=custom_categories,
            custom_instructions=custom_instructions,
            immutable=immutable,
            expiration_date=expiration_date,
            org_id=org_id,
            project_id=project_id,
            version=version,
            request_options=request_options,
        )
        return _response.data

    async def delete(
        self, memory_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MemoriesDeleteResponse:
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
        MemoriesDeleteResponse
            Successful deletion of memory

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.memories.delete(
                memory_id="memory_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete(memory_id, request_options=request_options)
        return _response.data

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
    ) -> typing.List[MemoriesListV2ResponseItem]:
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
        typing.List[MemoriesListV2ResponseItem]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.memories.list_v2()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_v2(
            filters=filters,
            fields=fields,
            org_id=org_id,
            project_id=project_id,
            page=page,
            page_size=page_size,
            request_options=request_options,
        )
        return _response.data

    async def events_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.memories.events_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.events_list(request_options=request_options)
        return _response.data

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
    ) -> typing.List[MemoriesSearchCreateResponseItem]:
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
        typing.List[MemoriesSearchCreateResponseItem]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.memories.search_create(
                query="query",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_create(
            query=query,
            agent_id=agent_id,
            user_id=user_id,
            app_id=app_id,
            run_id=run_id,
            metadata=metadata,
            top_k=top_k,
            fields=fields,
            rerank=rerank,
            keyword_search=keyword_search,
            output_format=output_format,
            org_id=org_id,
            project_id=project_id,
            filter_memories=filter_memories,
            categories=categories,
            only_metadata_based_search=only_metadata_based_search,
            request_options=request_options,
        )
        return _response.data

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
    ) -> typing.List[MemoriesSearchV2ResponseItem]:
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
        typing.List[MemoriesSearchV2ResponseItem]


        Examples
        --------
        import asyncio

        from fern.memories import MemorySearchInputV2Filters

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.memories.search_v2(
                query="query",
                filters=MemorySearchInputV2Filters(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_v2(
            query=query,
            filters=filters,
            top_k=top_k,
            fields=fields,
            rerank=rerank,
            keyword_search=keyword_search,
            filter_memories=filter_memories,
            threshold=threshold,
            org_id=org_id,
            project_id=project_id,
            request_options=request_options,
        )
        return _response.data

    async def read(
        self, memory_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MemoriesReadResponse:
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
        MemoriesReadResponse
            Successfully retrieved the memory

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.memories.read(
                memory_id="memory_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read(memory_id, request_options=request_options)
        return _response.data

    async def update(
        self,
        memory_id: str,
        *,
        text: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemoriesUpdateResponse:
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
        MemoriesUpdateResponse
            Successfully updated memory

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.memories.update(
                memory_id="memory_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update(memory_id, text=text, request_options=request_options)
        return _response.data

    async def history_list(
        self, memory_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MemoriesHistoryListResponseItem]:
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
        typing.List[MemoriesHistoryListResponseItem]
            Successfully retrieved the memory history

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.memories.history_list(
                memory_id="memory_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.history_list(memory_id, request_options=request_options)
        return _response.data

    async def batch_update(
        self,
        *,
        memories: typing.Sequence[MemoriesBatchUpdateRequestMemoriesItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemoriesBatchUpdateResponse:
        """
        Batch update multiple memories (up to 1000) in a single API call.

        Parameters
        ----------
        memories : typing.Sequence[MemoriesBatchUpdateRequestMemoriesItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemoriesBatchUpdateResponse
            Successfully updated memories

        Examples
        --------
        import asyncio

        from fern.memories import MemoriesBatchUpdateRequestMemoriesItem

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.memories.batch_update(
                memories=[
                    MemoriesBatchUpdateRequestMemoriesItem(
                        memory_id="memory_id",
                        text="text",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.batch_update(memories=memories, request_options=request_options)
        return _response.data

    async def batch_delete(
        self, *, memory_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> MemoriesBatchDeleteResponse:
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
        MemoriesBatchDeleteResponse
            Successfully deleted memories

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.memories.batch_delete(
                memory_ids=["memory_ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.batch_delete(memory_ids=memory_ids, request_options=request_options)
        return _response.data
