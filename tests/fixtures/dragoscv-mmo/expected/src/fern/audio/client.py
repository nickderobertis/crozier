

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.authorized_audio_device import AuthorizedAudioDevice
from .raw_client import AsyncRawAudioClient, RawAudioClient
from .types.authorize_audio_devices_response import AuthorizeAudioDevicesResponse
from .types.list_audio_devices_response import ListAudioDevicesResponse


OMIT = typing.cast(typing.Any, ...)


class AudioClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAudioClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAudioClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAudioClient
        """
        return self._raw_client

    def stream_audio(
        self,
        file_path: str,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        range: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Express 5 splat route (`/audio/*filePath`). Supports HTTP Range.
        Requests for `/audio/native/*`, `/audio/devices` and `/audio/devices/*`
        fall through to their own handlers.

        Parameters
        ----------
        file_path : str
            URL-encoded absolute path (may contain slashes).

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        range : typing.Optional[str]
            HTTP byte range, e.g. `bytes=0-`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Whole file

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.audio.stream_audio(
            file_path="filePath",
        )
        """
        with self._raw_client.stream_audio(file_path, t=t, u=u, range=range, request_options=request_options) as r:
            yield from r.data

    def list_audio_devices(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListAudioDevicesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAudioDevicesResponse
            Devices

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.audio.list_audio_devices()
        """
        _response = self._raw_client.list_audio_devices(request_options=request_options)
        return _response.data

    def authorize_audio_devices(
        self,
        *,
        devices: typing.Sequence[AuthorizedAudioDevice],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AuthorizeAudioDevicesResponse:
        """
        Parameters
        ----------
        devices : typing.Sequence[AuthorizedAudioDevice]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthorizeAudioDevicesResponse
            Updated

        Examples
        --------
        from fern import AuthorizedAudioDevice, AuthorizedAudioDeviceDirection, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.audio.authorize_audio_devices(
            devices=[
                AuthorizedAudioDevice(
                    name="name",
                    direction=AuthorizedAudioDeviceDirection.INPUT,
                    backend="backend",
                )
            ],
        )
        """
        _response = self._raw_client.authorize_audio_devices(devices=devices, request_options=request_options)
        return _response.data


class AsyncAudioClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAudioClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAudioClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAudioClient
        """
        return self._raw_client

    async def stream_audio(
        self,
        file_path: str,
        *,
        t: typing.Optional[str] = None,
        u: typing.Optional[str] = None,
        range: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Express 5 splat route (`/audio/*filePath`). Supports HTTP Range.
        Requests for `/audio/native/*`, `/audio/devices` and `/audio/devices/*`
        fall through to their own handlers.

        Parameters
        ----------
        file_path : str
            URL-encoded absolute path (may contain slashes).

        t : typing.Optional[str]
            Device token (alternative to the `x-device-token` header).

        u : typing.Optional[str]
            User id, copied into the `x-user-id` header.

        range : typing.Optional[str]
            HTTP byte range, e.g. `bytes=0-`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Whole file

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.audio.stream_audio(
                file_path="filePath",
            )


        asyncio.run(main())
        """
        async with self._raw_client.stream_audio(
            file_path, t=t, u=u, range=range, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def list_audio_devices(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListAudioDevicesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAudioDevicesResponse
            Devices

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.audio.list_audio_devices()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_audio_devices(request_options=request_options)
        return _response.data

    async def authorize_audio_devices(
        self,
        *,
        devices: typing.Sequence[AuthorizedAudioDevice],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AuthorizeAudioDevicesResponse:
        """
        Parameters
        ----------
        devices : typing.Sequence[AuthorizedAudioDevice]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthorizeAudioDevicesResponse
            Updated

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            AuthorizedAudioDevice,
            AuthorizedAudioDeviceDirection,
        )

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.audio.authorize_audio_devices(
                devices=[
                    AuthorizedAudioDevice(
                        name="name",
                        direction=AuthorizedAudioDeviceDirection.INPUT,
                        backend="backend",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.authorize_audio_devices(devices=devices, request_options=request_options)
        return _response.data
