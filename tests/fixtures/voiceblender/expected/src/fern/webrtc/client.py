

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.web_rtc_offer_result import WebRtcOfferResult
from .raw_client import AsyncRawWebrtcClient, RawWebrtcClient


OMIT = typing.cast(typing.Any, ...)


class WebrtcClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWebrtcClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWebrtcClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWebrtcClient
        """
        return self._raw_client

    def offer(
        self,
        *,
        sdp: str,
        app_id: typing.Optional[str] = OMIT,
        custom_data: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebRtcOfferResult:
        """
        Parameters
        ----------
        sdp : str
            SDP offer from the browser

        app_id : typing.Optional[str]
            Application identifier. Carried through to all events emitted for this leg, and matched against the VSI `app_id` filter.

        custom_data : typing.Optional[typing.Any]
            Opaque application JSON attached to the leg. Any JSON value is accepted (object, array, string, number, boolean). It is echoed on the leg view and carried at the top level of every event published for this leg, so external state can be correlated without keeping a leg_id lookup table. Capped by CUSTOM_DATA_MAX_BYTES (default 1024 bytes, 0 = unlimited).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebRtcOfferResult
            SDP answer with leg ID

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.webrtc.offer(
            sdp="sdp",
        )
        """
        _response = self._raw_client.offer(
            sdp=sdp, app_id=app_id, custom_data=custom_data, request_options=request_options
        )
        return _response.data


class AsyncWebrtcClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWebrtcClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWebrtcClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWebrtcClient
        """
        return self._raw_client

    async def offer(
        self,
        *,
        sdp: str,
        app_id: typing.Optional[str] = OMIT,
        custom_data: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebRtcOfferResult:
        """
        Parameters
        ----------
        sdp : str
            SDP offer from the browser

        app_id : typing.Optional[str]
            Application identifier. Carried through to all events emitted for this leg, and matched against the VSI `app_id` filter.

        custom_data : typing.Optional[typing.Any]
            Opaque application JSON attached to the leg. Any JSON value is accepted (object, array, string, number, boolean). It is echoed on the leg view and carried at the top level of every event published for this leg, so external state can be correlated without keeping a leg_id lookup table. Capped by CUSTOM_DATA_MAX_BYTES (default 1024 bytes, 0 = unlimited).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebRtcOfferResult
            SDP answer with leg ID

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.webrtc.offer(
                sdp="sdp",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.offer(
            sdp=sdp, app_id=app_id, custom_data=custom_data, request_options=request_options
        )
        return _response.data
