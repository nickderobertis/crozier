

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.well_known import WellKnown
from .raw_client import AsyncRawWellKnownGeneralApiInformationClient, RawWellKnownGeneralApiInformationClient


class WellKnownGeneralApiInformationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWellKnownGeneralApiInformationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWellKnownGeneralApiInformationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWellKnownGeneralApiInformationClient
        """
        return self._raw_client

    def well_known_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> WellKnown:
        """
        The `.well-known` endpoint provides information about the device.

        Following the well-known URI guidelines according to RFC 5785, it is always accessible under the identical path {baseUrl}/.well-known/eltako/devices, regardless of the REST API version.

        This request does not require any authorization as it is supposed to be public and reachable without having to know anything about the server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WellKnown
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.well_known_general_api_information.well_known_get()
        """
        _response = self._raw_client.well_known_get(request_options=request_options)
        return _response.data


class AsyncWellKnownGeneralApiInformationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWellKnownGeneralApiInformationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWellKnownGeneralApiInformationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWellKnownGeneralApiInformationClient
        """
        return self._raw_client

    async def well_known_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> WellKnown:
        """
        The `.well-known` endpoint provides information about the device.

        Following the well-known URI guidelines according to RFC 5785, it is always accessible under the identical path {baseUrl}/.well-known/eltako/devices, regardless of the REST API version.

        This request does not require any authorization as it is supposed to be public and reachable without having to know anything about the server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WellKnown
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.well_known_general_api_information.well_known_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.well_known_get(request_options=request_options)
        return _response.data
