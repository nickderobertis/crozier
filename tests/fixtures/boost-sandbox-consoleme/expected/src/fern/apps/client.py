

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.web_response import WebResponse
from .raw_client import AsyncRawAppsClient, RawAppsClient


class AppsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAppsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAppsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAppsClient
        """
        return self._raw_client

    def get_a_resource_url_from_an_arn(
        self, *, arn: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> WebResponse:
        """
        Parameters
        ----------
        arn : typing.Optional[str]
            The AWS ARN to get the resource URL for

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebResponse
            OK - the URL was successfully generated

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.apps.get_a_resource_url_from_an_arn()
        """
        _response = self._raw_client.get_a_resource_url_from_an_arn(arn=arn, request_options=request_options)
        return _response.data


class AsyncAppsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAppsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAppsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAppsClient
        """
        return self._raw_client

    async def get_a_resource_url_from_an_arn(
        self, *, arn: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> WebResponse:
        """
        Parameters
        ----------
        arn : typing.Optional[str]
            The AWS ARN to get the resource URL for

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebResponse
            OK - the URL was successfully generated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.apps.get_a_resource_url_from_an_arn()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_resource_url_from_an_arn(arn=arn, request_options=request_options)
        return _response.data
