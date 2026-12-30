

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.activity_log_list_response import ActivityLogListResponse
from .raw_client import AsyncRawActivityLogsClient, RawActivityLogsClient


class ActivityLogsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawActivityLogsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawActivityLogsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawActivityLogsClient
        """
        return self._raw_client

    def list_activity_logs(
        self,
        *,
        skip: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        resource_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActivityLogListResponse:
        """
        Retrieve a paginated list of activity logs for the authenticated user with optional filtering.

        Parameters
        ----------
        skip : typing.Optional[int]
            Number of items to skip for pagination

        limit : typing.Optional[int]
            Maximum items to return (max: 100)

        resource_type : typing.Optional[str]
            Filter by resource type (project, crawl_job, dataset, api_key, etc.)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActivityLogListResponse
            Successfully retrieved activity logs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.activity_logs.list_activity_logs()
        """
        _response = self._raw_client.list_activity_logs(
            skip=skip, limit=limit, resource_type=resource_type, request_options=request_options
        )
        return _response.data


class AsyncActivityLogsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawActivityLogsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawActivityLogsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawActivityLogsClient
        """
        return self._raw_client

    async def list_activity_logs(
        self,
        *,
        skip: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        resource_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActivityLogListResponse:
        """
        Retrieve a paginated list of activity logs for the authenticated user with optional filtering.

        Parameters
        ----------
        skip : typing.Optional[int]
            Number of items to skip for pagination

        limit : typing.Optional[int]
            Maximum items to return (max: 100)

        resource_type : typing.Optional[str]
            Filter by resource type (project, crawl_job, dataset, api_key, etc.)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActivityLogListResponse
            Successfully retrieved activity logs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.activity_logs.list_activity_logs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_activity_logs(
            skip=skip, limit=limit, resource_type=resource_type, request_options=request_options
        )
        return _response.data
