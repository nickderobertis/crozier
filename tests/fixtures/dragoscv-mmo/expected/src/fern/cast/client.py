

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ok import Ok
from .raw_client import AsyncRawCastClient, RawCastClient
from .types.cast_command_request_action import CastCommandRequestAction
from .types.cast_command_request_value import CastCommandRequestValue
from .types.cast_list_devices_request_refresh import CastListDevicesRequestRefresh
from .types.cast_list_devices_response import CastListDevicesResponse
from .types.cast_status_response import CastStatusResponse


OMIT = typing.cast(typing.Any, ...)


class CastClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCastClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCastClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCastClient
        """
        return self._raw_client

    def list_devices(
        self,
        *,
        refresh: typing.Optional[CastListDevicesRequestRefresh] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CastListDevicesResponse:
        """
        Parameters
        ----------
        refresh : typing.Optional[CastListDevicesRequestRefresh]
            Force SSDP rediscovery.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CastListDevicesResponse
            Devices

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.cast.list_devices()
        """
        _response = self._raw_client.list_devices(refresh=refresh, request_options=request_options)
        return _response.data

    def play(
        self,
        *,
        device_id: str,
        url: str,
        mime: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        thumb: typing.Optional[str] = OMIT,
        subtitle_url: typing.Optional[str] = OMIT,
        start_sec: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Ok:
        """
        Parameters
        ----------
        device_id : str
            `dlna:<udn>` or `ha:media_player.<id>`.

        url : str

        mime : typing.Optional[str]

        title : typing.Optional[str]

        thumb : typing.Optional[str]

        subtitle_url : typing.Optional[str]

        start_sec : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ok
            Playing

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.cast.play(
            device_id="deviceId",
            url="url",
        )
        """
        _response = self._raw_client.play(
            device_id=device_id,
            url=url,
            mime=mime,
            title=title,
            thumb=thumb,
            subtitle_url=subtitle_url,
            start_sec=start_sec,
            request_options=request_options,
        )
        return _response.data

    def command(
        self,
        *,
        device_id: str,
        action: CastCommandRequestAction,
        value: typing.Optional[CastCommandRequestValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Ok:
        """
        Parameters
        ----------
        device_id : str

        action : CastCommandRequestAction

        value : typing.Optional[CastCommandRequestValue]
            Seconds for `seek`, level for `volume_set`, flag for `volume_mute`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ok
            Applied

        Examples
        --------
        from fern.cast import CastCommandRequestAction

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.cast.command(
            device_id="deviceId",
            action=CastCommandRequestAction.PLAY,
        )
        """
        _response = self._raw_client.command(
            device_id=device_id, action=action, value=value, request_options=request_options
        )
        return _response.data

    def status(self, device_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> CastStatusResponse:
        """
        Parameters
        ----------
        device_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CastStatusResponse
            Status

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.cast.status(
            device_id="deviceId",
        )
        """
        _response = self._raw_client.status(device_id, request_options=request_options)
        return _response.data


class AsyncCastClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCastClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCastClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCastClient
        """
        return self._raw_client

    async def list_devices(
        self,
        *,
        refresh: typing.Optional[CastListDevicesRequestRefresh] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CastListDevicesResponse:
        """
        Parameters
        ----------
        refresh : typing.Optional[CastListDevicesRequestRefresh]
            Force SSDP rediscovery.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CastListDevicesResponse
            Devices

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.cast.list_devices()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_devices(refresh=refresh, request_options=request_options)
        return _response.data

    async def play(
        self,
        *,
        device_id: str,
        url: str,
        mime: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        thumb: typing.Optional[str] = OMIT,
        subtitle_url: typing.Optional[str] = OMIT,
        start_sec: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Ok:
        """
        Parameters
        ----------
        device_id : str
            `dlna:<udn>` or `ha:media_player.<id>`.

        url : str

        mime : typing.Optional[str]

        title : typing.Optional[str]

        thumb : typing.Optional[str]

        subtitle_url : typing.Optional[str]

        start_sec : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ok
            Playing

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.cast.play(
                device_id="deviceId",
                url="url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.play(
            device_id=device_id,
            url=url,
            mime=mime,
            title=title,
            thumb=thumb,
            subtitle_url=subtitle_url,
            start_sec=start_sec,
            request_options=request_options,
        )
        return _response.data

    async def command(
        self,
        *,
        device_id: str,
        action: CastCommandRequestAction,
        value: typing.Optional[CastCommandRequestValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Ok:
        """
        Parameters
        ----------
        device_id : str

        action : CastCommandRequestAction

        value : typing.Optional[CastCommandRequestValue]
            Seconds for `seek`, level for `volume_set`, flag for `volume_mute`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ok
            Applied

        Examples
        --------
        import asyncio

        from fern.cast import CastCommandRequestAction

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.cast.command(
                device_id="deviceId",
                action=CastCommandRequestAction.PLAY,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.command(
            device_id=device_id, action=action, value=value, request_options=request_options
        )
        return _response.data

    async def status(
        self, device_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CastStatusResponse:
        """
        Parameters
        ----------
        device_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CastStatusResponse
            Status

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.cast.status(
                device_id="deviceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.status(device_id, request_options=request_options)
        return _response.data
