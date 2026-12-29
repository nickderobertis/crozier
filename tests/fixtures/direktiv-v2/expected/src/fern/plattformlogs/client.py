

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawPlattformlogsClient, RawPlattformlogsClient
from .types.get_api_v2namespaces_namespace_logs_response import GetApiV2NamespacesNamespaceLogsResponse


class PlattformlogsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPlattformlogsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPlattformlogsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPlattformlogsClient
        """
        return self._raw_client

    def api_for_listing_the_last200log_entries_for_a_given_resource(
        self,
        namespace: str,
        *,
        instance: typing.Optional[str] = None,
        route: typing.Optional[str] = None,
        activity: typing.Optional[str] = None,
        trace: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV2NamespacesNamespaceLogsResponse:
        """
        Parameters
        ----------
        namespace : str

        instance : typing.Optional[str]

        route : typing.Optional[str]

        activity : typing.Optional[str]

        trace : typing.Optional[str]

        before : typing.Optional[str]
            Optional argument for using to request logs older then the given time.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceLogsResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.plattformlogs.api_for_listing_the_last200log_entries_for_a_given_resource(
            namespace="namespace",
        )
        """
        _response = self._raw_client.api_for_listing_the_last200log_entries_for_a_given_resource(
            namespace,
            instance=instance,
            route=route,
            activity=activity,
            trace=trace,
            before=before,
            request_options=request_options,
        )
        return _response.data

    def api_for_sse_streaming_of_incoming_logs_stating_the_systems_current_time(
        self,
        namespace: str,
        *,
        instance: typing.Optional[str] = None,
        route: typing.Optional[str] = None,
        activity: typing.Optional[str] = None,
        trace: typing.Optional[str] = None,
        last_event_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[typing.Any]:
        """
        Parameters
        ----------
        namespace : str

        instance : typing.Optional[str]

        route : typing.Optional[str]

        activity : typing.Optional[str]

        trace : typing.Optional[str]

        last_event_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[typing.Any]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        response = client.plattformlogs.api_for_sse_streaming_of_incoming_logs_stating_the_systems_current_time(
            namespace="namespace",
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.api_for_sse_streaming_of_incoming_logs_stating_the_systems_current_time(
            namespace,
            instance=instance,
            route=route,
            activity=activity,
            trace=trace,
            last_event_id=last_event_id,
            request_options=request_options,
        ) as r:
            yield from r.data


class AsyncPlattformlogsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPlattformlogsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPlattformlogsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPlattformlogsClient
        """
        return self._raw_client

    async def api_for_listing_the_last200log_entries_for_a_given_resource(
        self,
        namespace: str,
        *,
        instance: typing.Optional[str] = None,
        route: typing.Optional[str] = None,
        activity: typing.Optional[str] = None,
        trace: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV2NamespacesNamespaceLogsResponse:
        """
        Parameters
        ----------
        namespace : str

        instance : typing.Optional[str]

        route : typing.Optional[str]

        activity : typing.Optional[str]

        trace : typing.Optional[str]

        before : typing.Optional[str]
            Optional argument for using to request logs older then the given time.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceLogsResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.plattformlogs.api_for_listing_the_last200log_entries_for_a_given_resource(
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.api_for_listing_the_last200log_entries_for_a_given_resource(
            namespace,
            instance=instance,
            route=route,
            activity=activity,
            trace=trace,
            before=before,
            request_options=request_options,
        )
        return _response.data

    async def api_for_sse_streaming_of_incoming_logs_stating_the_systems_current_time(
        self,
        namespace: str,
        *,
        instance: typing.Optional[str] = None,
        route: typing.Optional[str] = None,
        activity: typing.Optional[str] = None,
        trace: typing.Optional[str] = None,
        last_event_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[typing.Any]:
        """
        Parameters
        ----------
        namespace : str

        instance : typing.Optional[str]

        route : typing.Optional[str]

        activity : typing.Optional[str]

        trace : typing.Optional[str]

        last_event_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[typing.Any]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            response = client.plattformlogs.api_for_sse_streaming_of_incoming_logs_stating_the_systems_current_time(
                namespace="namespace",
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.api_for_sse_streaming_of_incoming_logs_stating_the_systems_current_time(
            namespace,
            instance=instance,
            route=route,
            activity=activity,
            trace=trace,
            last_event_id=last_event_id,
            request_options=request_options,
        ) as r:
            async for _chunk in r.data:
                yield _chunk
