

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.identify_object import IdentifyObject
from .raw_client import AsyncRawAppleHomeClient, RawAppleHomeClient


class AppleHomeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAppleHomeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAppleHomeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAppleHomeClient
        """
        return self._raw_client

    def identify_post(self, *, request_options: typing.Optional[RequestOptions] = None) -> IdentifyObject:
        """
        Identify device for Apple Home.

        The response will be status code `204` for any unpaired device.
        If the device is already paired it will responde a status code of `400`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentifyObject
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.apple_home.identify_post()
        """
        _response = self._raw_client.identify_post(request_options=request_options)
        return _response.data


class AsyncAppleHomeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAppleHomeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAppleHomeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAppleHomeClient
        """
        return self._raw_client

    async def identify_post(self, *, request_options: typing.Optional[RequestOptions] = None) -> IdentifyObject:
        """
        Identify device for Apple Home.

        The response will be status code `204` for any unpaired device.
        If the device is already paired it will responde a status code of `400`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentifyObject
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.apple_home.identify_post()


        asyncio.run(main())
        """
        _response = await self._raw_client.identify_post(request_options=request_options)
        return _response.data
