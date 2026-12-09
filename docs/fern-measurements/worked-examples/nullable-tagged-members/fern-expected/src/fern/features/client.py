

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.crs import Crs
from ..types.feature import Feature
from ..types.trs import Trs
from .raw_client import AsyncRawFeaturesClient, RawFeaturesClient


OMIT = typing.cast(typing.Any, ...)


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

    def create_feature(
        self,
        *,
        id: str,
        crs: typing.Optional[Crs] = OMIT,
        trs: typing.Optional[Trs] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Feature:
        """
        Parameters
        ----------
        id : str

        crs : typing.Optional[Crs]

        trs : typing.Optional[Trs]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Feature
            stored

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.features.create_feature(
            id="id",
        )
        """
        _response = self._raw_client.create_feature(id=id, crs=crs, trs=trs, request_options=request_options)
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

    async def create_feature(
        self,
        *,
        id: str,
        crs: typing.Optional[Crs] = OMIT,
        trs: typing.Optional[Trs] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Feature:
        """
        Parameters
        ----------
        id : str

        crs : typing.Optional[Crs]

        trs : typing.Optional[Trs]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Feature
            stored

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.features.create_feature(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_feature(id=id, crs=crs, trs=trs, request_options=request_options)
        return _response.data
