

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.judged_search_response import JudgedSearchResponse
from .raw_client import AsyncRawDiscoveryClient, RawDiscoveryClient


OMIT = typing.cast(typing.Any, ...)


class DiscoveryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDiscoveryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDiscoveryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDiscoveryClient
        """
        return self._raw_client

    def search(
        self, *, preset_id: str, query: str, request_options: typing.Optional[RequestOptions] = None
    ) -> JudgedSearchResponse:
        """
        Federated search across DuckDuckGo, YouTube, and OpenAlex.

        Rate limited to 20 requests per minute per user.
        Source labels: ddgs=DuckDuckGo, youtube=YouTube, openalex=OpenAlex

        Parameters
        ----------
        preset_id : str

        query : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JudgedSearchResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.discovery.search(
            preset_id="preset_id",
            query="query",
        )
        """
        _response = self._raw_client.search(preset_id=preset_id, query=query, request_options=request_options)
        return _response.data

    def search_stream(
        self, *, preset_id: str, query: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        SSE stream of search pipeline progress.

        Emits `SearchStageEvent` messages under the `stage` event name as the
        multi-agent pipeline executes.  Rate limited to 20 requests per minute
        per user.

        The stream always terminates with a ``complete / done`` event whose
        ``data`` field contains the full ``JudgedSearchResponse``.

        Parameters
        ----------
        preset_id : str

        query : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.discovery.search_stream(
            preset_id="preset_id",
            query="query",
        )
        """
        _response = self._raw_client.search_stream(preset_id=preset_id, query=query, request_options=request_options)
        return _response.data

    def evaluate_resource(
        self,
        *,
        search_id: str,
        preset_id: str,
        resource_url: str,
        resource_title: str,
        resource_source: str,
        query: str,
        resource_snippet: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Phase 2: evaluate a single resource using stored RAG context.

        Called per-resource after the SSE stream (Phase 1) completes.
        Each call runs Triage + Risk Scanner + Final Judge for one resource.

        Parameters
        ----------
        search_id : str

        preset_id : str

        resource_url : str

        resource_title : str

        resource_source : str

        query : str

        resource_snippet : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.discovery.evaluate_resource(
            search_id="search_id",
            preset_id="preset_id",
            resource_url="resource_url",
            resource_title="resource_title",
            resource_source="resource_source",
            query="query",
        )
        """
        _response = self._raw_client.evaluate_resource(
            search_id=search_id,
            preset_id=preset_id,
            resource_url=resource_url,
            resource_title=resource_title,
            resource_source=resource_source,
            query=query,
            resource_snippet=resource_snippet,
            request_options=request_options,
        )
        return _response.data

    def get_evaluation_endpoint(
        self, evaluation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[typing.Dict[str, typing.Any]]:
        """
        Fetch evaluation data by ID.

        Parameters
        ----------
        evaluation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[typing.Dict[str, typing.Any]]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.discovery.get_evaluation_endpoint(
            evaluation_id="evaluation_id",
        )
        """
        _response = self._raw_client.get_evaluation_endpoint(evaluation_id, request_options=request_options)
        return _response.data


class AsyncDiscoveryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDiscoveryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDiscoveryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDiscoveryClient
        """
        return self._raw_client

    async def search(
        self, *, preset_id: str, query: str, request_options: typing.Optional[RequestOptions] = None
    ) -> JudgedSearchResponse:
        """
        Federated search across DuckDuckGo, YouTube, and OpenAlex.

        Rate limited to 20 requests per minute per user.
        Source labels: ddgs=DuckDuckGo, youtube=YouTube, openalex=OpenAlex

        Parameters
        ----------
        preset_id : str

        query : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JudgedSearchResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.discovery.search(
                preset_id="preset_id",
                query="query",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search(preset_id=preset_id, query=query, request_options=request_options)
        return _response.data

    async def search_stream(
        self, *, preset_id: str, query: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        SSE stream of search pipeline progress.

        Emits `SearchStageEvent` messages under the `stage` event name as the
        multi-agent pipeline executes.  Rate limited to 20 requests per minute
        per user.

        The stream always terminates with a ``complete / done`` event whose
        ``data`` field contains the full ``JudgedSearchResponse``.

        Parameters
        ----------
        preset_id : str

        query : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.discovery.search_stream(
                preset_id="preset_id",
                query="query",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_stream(
            preset_id=preset_id, query=query, request_options=request_options
        )
        return _response.data

    async def evaluate_resource(
        self,
        *,
        search_id: str,
        preset_id: str,
        resource_url: str,
        resource_title: str,
        resource_source: str,
        query: str,
        resource_snippet: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Phase 2: evaluate a single resource using stored RAG context.

        Called per-resource after the SSE stream (Phase 1) completes.
        Each call runs Triage + Risk Scanner + Final Judge for one resource.

        Parameters
        ----------
        search_id : str

        preset_id : str

        resource_url : str

        resource_title : str

        resource_source : str

        query : str

        resource_snippet : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.discovery.evaluate_resource(
                search_id="search_id",
                preset_id="preset_id",
                resource_url="resource_url",
                resource_title="resource_title",
                resource_source="resource_source",
                query="query",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.evaluate_resource(
            search_id=search_id,
            preset_id=preset_id,
            resource_url=resource_url,
            resource_title=resource_title,
            resource_source=resource_source,
            query=query,
            resource_snippet=resource_snippet,
            request_options=request_options,
        )
        return _response.data

    async def get_evaluation_endpoint(
        self, evaluation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[typing.Dict[str, typing.Any]]:
        """
        Fetch evaluation data by ID.

        Parameters
        ----------
        evaluation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[typing.Dict[str, typing.Any]]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.discovery.get_evaluation_endpoint(
                evaluation_id="evaluation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_evaluation_endpoint(evaluation_id, request_options=request_options)
        return _response.data
