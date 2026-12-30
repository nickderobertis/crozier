

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.generic_object import GenericObject
from .raw_client import AsyncRawFeaturesClient, RawFeaturesClient


class FeaturesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFeaturesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFeaturesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFeaturesClient
        """
        return self._raw_client

    def list_features(self, *, request_options: typing.Optional[RequestOptions] = None) -> GenericObject:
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
        client.features.list_features()
        """
        _response = self._raw_client.list_features(request_options=request_options)
        return _response.data


class AsyncFeaturesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFeaturesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFeaturesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFeaturesClient
        """
        return self._raw_client

    async def list_features(self, *, request_options: typing.Optional[RequestOptions] = None) -> GenericObject:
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
            await client.features.list_features()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_features(request_options=request_options)
        return _response.data
