

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawLocateApiClient, RawLocateApiClient


class LocateApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLocateApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLocateApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLocateApiClient
        """
        return self._raw_client

    def locate(
        self,
        *,
        latitude: float,
        longitude: float,
        name: str,
        remarks: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        latitude : float

        longitude : float

        name : str

        remarks : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.locate_api.locate(
            latitude=1.1,
            longitude=1.1,
            name="name",
            remarks="remarks",
        )
        """
        _response = self._raw_client.locate(
            latitude=latitude, longitude=longitude, name=name, remarks=remarks, request_options=request_options
        )
        return _response.data


class AsyncLocateApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLocateApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLocateApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLocateApiClient
        """
        return self._raw_client

    async def locate(
        self,
        *,
        latitude: float,
        longitude: float,
        name: str,
        remarks: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        latitude : float

        longitude : float

        name : str

        remarks : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.locate_api.locate(
                latitude=1.1,
                longitude=1.1,
                name="name",
                remarks="remarks",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.locate(
            latitude=latitude, longitude=longitude, name=name, remarks=remarks, request_options=request_options
        )
        return _response.data
