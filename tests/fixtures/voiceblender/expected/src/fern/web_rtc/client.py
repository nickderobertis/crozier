

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.status_response import StatusResponse
from ..types.web_rtc_candidates_result import WebRtcCandidatesResult
from .raw_client import AsyncRawWebRtcClient, RawWebRtcClient


class WebRtcClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWebRtcClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWebRtcClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWebRtcClient
        """
        return self._raw_client

    def get_ice_candidates(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WebRtcCandidatesResult:
        """
        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebRtcCandidatesResult
            Buffered ICE candidates

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.web_rtc.get_ice_candidates(
            id="id",
        )
        """
        _response = self._raw_client.get_ice_candidates(id, request_options=request_options)
        return _response.data

    def add_ice_candidate(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Candidate added

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.web_rtc.add_ice_candidate(
            id="id",
        )
        """
        _response = self._raw_client.add_ice_candidate(id, request_options=request_options)
        return _response.data


class AsyncWebRtcClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWebRtcClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWebRtcClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWebRtcClient
        """
        return self._raw_client

    async def get_ice_candidates(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WebRtcCandidatesResult:
        """
        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebRtcCandidatesResult
            Buffered ICE candidates

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.web_rtc.get_ice_candidates(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ice_candidates(id, request_options=request_options)
        return _response.data

    async def add_ice_candidate(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatusResponse:
        """
        Parameters
        ----------
        id : str
            Leg ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatusResponse
            Candidate added

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.web_rtc.add_ice_candidate(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_ice_candidate(id, request_options=request_options)
        return _response.data
