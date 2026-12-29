

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.action_response import ActionResponse
from ..types.generic_object import GenericObject
from .raw_client import AsyncRawGatewayClient, RawGatewayClient


OMIT = typing.cast(typing.Any, ...)


class GatewayClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawGatewayClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawGatewayClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawGatewayClient
        """
        return self._raw_client

    def update_gateway_automatic_software_updates(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.gateway.update_gateway_automatic_software_updates(
            home_id="homeId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_gateway_automatic_software_updates(
            home_id, request=request, request_options=request_options
        )
        return _response.data

    def list_gateways(self, *, request_options: typing.Optional[RequestOptions] = None) -> GenericObject:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GenericObject
            Successful response; exact shape varies by endpoint and app version.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.gateway.list_gateways()
        """
        _response = self._raw_client.list_gateways(request_options=request_options)
        return _response.data

    def update_gateway_software(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Potentially disruptive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.gateway.update_gateway_software(
            home_id="homeId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_gateway_software(home_id, request=request, request_options=request_options)
        return _response.data


class AsyncGatewayClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawGatewayClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawGatewayClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawGatewayClient
        """
        return self._raw_client

    async def update_gateway_automatic_software_updates(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.gateway.update_gateway_automatic_software_updates(
                home_id="homeId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_gateway_automatic_software_updates(
            home_id, request=request, request_options=request_options
        )
        return _response.data

    async def list_gateways(self, *, request_options: typing.Optional[RequestOptions] = None) -> GenericObject:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GenericObject
            Successful response; exact shape varies by endpoint and app version.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.gateway.list_gateways()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_gateways(request_options=request_options)
        return _response.data

    async def update_gateway_software(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Potentially disruptive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.gateway.update_gateway_software(
                home_id="homeId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_gateway_software(
            home_id, request=request, request_options=request_options
        )
        return _response.data
