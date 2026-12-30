

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.svix_url import SvixUrl
from .raw_client import AsyncRawWebhooksClient, RawWebhooksClient


class WebhooksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWebhooksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWebhooksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWebhooksClient
        """
        return self._raw_client

    def createsvixapp(self, *, request_options: typing.Optional[RequestOptions] = None) -> SvixUrl:
        """
        Create a Svix app and associate it with the current instance

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SvixUrl
            Response that contains a temporary Svix URL to access management dashboard

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.webhooks.createsvixapp()
        """
        _response = self._raw_client.createsvixapp(request_options=request_options)
        return _response.data

    def deletesvixapp(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a Svix app and disassociate it from the current instance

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
            token="YOUR_TOKEN",
        )
        client.webhooks.deletesvixapp()
        """
        _response = self._raw_client.deletesvixapp(request_options=request_options)
        return _response.data

    def generatesvixdashboardurl(self, *, request_options: typing.Optional[RequestOptions] = None) -> SvixUrl:
        """
        Generate a new url for accessing the Svix's management dashboard for that particular instance

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SvixUrl
            Response that contains a temporary Svix URL to access management dashboard

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.webhooks.generatesvixdashboardurl()
        """
        _response = self._raw_client.generatesvixdashboardurl(request_options=request_options)
        return _response.data


class AsyncWebhooksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWebhooksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWebhooksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWebhooksClient
        """
        return self._raw_client

    async def createsvixapp(self, *, request_options: typing.Optional[RequestOptions] = None) -> SvixUrl:
        """
        Create a Svix app and associate it with the current instance

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SvixUrl
            Response that contains a temporary Svix URL to access management dashboard

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webhooks.createsvixapp()


        asyncio.run(main())
        """
        _response = await self._raw_client.createsvixapp(request_options=request_options)
        return _response.data

    async def deletesvixapp(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a Svix app and disassociate it from the current instance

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webhooks.deletesvixapp()


        asyncio.run(main())
        """
        _response = await self._raw_client.deletesvixapp(request_options=request_options)
        return _response.data

    async def generatesvixdashboardurl(self, *, request_options: typing.Optional[RequestOptions] = None) -> SvixUrl:
        """
        Generate a new url for accessing the Svix's management dashboard for that particular instance

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SvixUrl
            Response that contains a temporary Svix URL to access management dashboard

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webhooks.generatesvixdashboardurl()


        asyncio.run(main())
        """
        _response = await self._raw_client.generatesvixdashboardurl(request_options=request_options)
        return _response.data
