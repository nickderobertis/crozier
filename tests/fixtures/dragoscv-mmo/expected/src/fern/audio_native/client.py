

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.audio_backend import AudioBackend
from ..types.scale_config import ScaleConfig
from ..types.success import Success
from .raw_client import AsyncRawAudioNativeClient, RawAudioNativeClient
from .types.get_native_audio_info_response import GetNativeAudioInfoResponse
from .types.get_native_audio_metrics_response import GetNativeAudioMetricsResponse
from .types.list_native_audio_devices_request_refresh import ListNativeAudioDevicesRequestRefresh
from .types.list_native_audio_devices_response import ListNativeAudioDevicesResponse
from .types.probe_native_audio_response import ProbeNativeAudioResponse
from .types.set_native_audio_fx_chain_request_items_item import SetNativeAudioFxChainRequestItemsItem
from .types.set_native_audio_fx_chain_response import SetNativeAudioFxChainResponse
from .types.start_native_audio_response import StartNativeAudioResponse


OMIT = typing.cast(typing.Any, ...)


class AudioNativeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAudioNativeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAudioNativeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAudioNativeClient
        """
        return self._raw_client

    def probe_native_audio(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProbeNativeAudioResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProbeNativeAudioResponse
            Beacon

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.audio_native.probe_native_audio()
        """
        _response = self._raw_client.probe_native_audio(request_options=request_options)
        return _response.data

    def get_native_audio_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetNativeAudioInfoResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetNativeAudioInfoResponse
            Engine info

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.audio_native.get_native_audio_info()
        """
        _response = self._raw_client.get_native_audio_info(request_options=request_options)
        return _response.data

    def list_native_audio_devices(
        self,
        *,
        backend: typing.Optional[AudioBackend] = None,
        refresh: typing.Optional[ListNativeAudioDevicesRequestRefresh] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListNativeAudioDevicesResponse:
        """
        Parameters
        ----------
        backend : typing.Optional[AudioBackend]

        refresh : typing.Optional[ListNativeAudioDevicesRequestRefresh]
            Bust the inventory cache.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListNativeAudioDevicesResponse
            Devices

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.audio_native.list_native_audio_devices()
        """
        _response = self._raw_client.list_native_audio_devices(
            backend=backend, refresh=refresh, request_options=request_options
        )
        return _response.data

    def start_native_audio(
        self,
        *,
        input_device_name: typing.Optional[str] = OMIT,
        input_backend: typing.Optional[AudioBackend] = OMIT,
        output_device_name: typing.Optional[str] = OMIT,
        output_backend: typing.Optional[AudioBackend] = OMIT,
        input_device_id: typing.Optional[int] = OMIT,
        output_device_id: typing.Optional[int] = OMIT,
        sample_rate: typing.Optional[int] = OMIT,
        frame_size: typing.Optional[int] = OMIT,
        backend: typing.Optional[AudioBackend] = OMIT,
        auto_correct: typing.Optional[bool] = OMIT,
        formant_preserve: typing.Optional[bool] = OMIT,
        scale: typing.Optional[ScaleConfig] = OMIT,
        minimize_latency: typing.Optional[bool] = OMIT,
        realtime_schedule: typing.Optional[bool] = OMIT,
        exclusive_mode: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StartNativeAudioResponse:
        """
        Parameters
        ----------
        input_device_name : typing.Optional[str]

        input_backend : typing.Optional[AudioBackend]

        output_device_name : typing.Optional[str]

        output_backend : typing.Optional[AudioBackend]

        input_device_id : typing.Optional[int]

        output_device_id : typing.Optional[int]

        sample_rate : typing.Optional[int]

        frame_size : typing.Optional[int]

        backend : typing.Optional[AudioBackend]

        auto_correct : typing.Optional[bool]

        formant_preserve : typing.Optional[bool]

        scale : typing.Optional[ScaleConfig]

        minimize_latency : typing.Optional[bool]

        realtime_schedule : typing.Optional[bool]

        exclusive_mode : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StartNativeAudioResponse
            Started

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.audio_native.start_native_audio()
        """
        _response = self._raw_client.start_native_audio(
            input_device_name=input_device_name,
            input_backend=input_backend,
            output_device_name=output_device_name,
            output_backend=output_backend,
            input_device_id=input_device_id,
            output_device_id=output_device_id,
            sample_rate=sample_rate,
            frame_size=frame_size,
            backend=backend,
            auto_correct=auto_correct,
            formant_preserve=formant_preserve,
            scale=scale,
            minimize_latency=minimize_latency,
            realtime_schedule=realtime_schedule,
            exclusive_mode=exclusive_mode,
            request_options=request_options,
        )
        return _response.data

    def stop_native_audio(self, *, request_options: typing.Optional[RequestOptions] = None) -> Success:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Stopped

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.audio_native.stop_native_audio()
        """
        _response = self._raw_client.stop_native_audio(request_options=request_options)
        return _response.data

    def get_native_audio_metrics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetNativeAudioMetricsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetNativeAudioMetricsResponse
            Metrics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.audio_native.get_native_audio_metrics()
        """
        _response = self._raw_client.get_native_audio_metrics(request_options=request_options)
        return _response.data

    def set_native_audio_scale(
        self,
        *,
        key_index: int,
        intervals: typing.Optional[typing.Sequence[int]] = OMIT,
        amount: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Success:
        """
        Parameters
        ----------
        key_index : int

        intervals : typing.Optional[typing.Sequence[int]]

        amount : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.audio_native.set_native_audio_scale(
            key_index=1,
        )
        """
        _response = self._raw_client.set_native_audio_scale(
            key_index=key_index, intervals=intervals, amount=amount, request_options=request_options
        )
        return _response.data

    def set_native_audio_autocorrect(
        self,
        *,
        enabled: typing.Optional[bool] = OMIT,
        formant_preserve: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Success:
        """
        Parameters
        ----------
        enabled : typing.Optional[bool]

        formant_preserve : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.audio_native.set_native_audio_autocorrect()
        """
        _response = self._raw_client.set_native_audio_autocorrect(
            enabled=enabled, formant_preserve=formant_preserve, request_options=request_options
        )
        return _response.data

    def set_native_audio_fx_chain(
        self,
        *,
        items: typing.Optional[typing.Sequence[SetNativeAudioFxChainRequestItemsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SetNativeAudioFxChainResponse:
        """
        Parameters
        ----------
        items : typing.Optional[typing.Sequence[SetNativeAudioFxChainRequestItemsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SetNativeAudioFxChainResponse
            Chain applied

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.audio_native.set_native_audio_fx_chain()
        """
        _response = self._raw_client.set_native_audio_fx_chain(items=items, request_options=request_options)
        return _response.data


class AsyncAudioNativeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAudioNativeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAudioNativeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAudioNativeClient
        """
        return self._raw_client

    async def probe_native_audio(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProbeNativeAudioResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProbeNativeAudioResponse
            Beacon

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.audio_native.probe_native_audio()


        asyncio.run(main())
        """
        _response = await self._raw_client.probe_native_audio(request_options=request_options)
        return _response.data

    async def get_native_audio_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetNativeAudioInfoResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetNativeAudioInfoResponse
            Engine info

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.audio_native.get_native_audio_info()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_native_audio_info(request_options=request_options)
        return _response.data

    async def list_native_audio_devices(
        self,
        *,
        backend: typing.Optional[AudioBackend] = None,
        refresh: typing.Optional[ListNativeAudioDevicesRequestRefresh] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListNativeAudioDevicesResponse:
        """
        Parameters
        ----------
        backend : typing.Optional[AudioBackend]

        refresh : typing.Optional[ListNativeAudioDevicesRequestRefresh]
            Bust the inventory cache.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListNativeAudioDevicesResponse
            Devices

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.audio_native.list_native_audio_devices()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_native_audio_devices(
            backend=backend, refresh=refresh, request_options=request_options
        )
        return _response.data

    async def start_native_audio(
        self,
        *,
        input_device_name: typing.Optional[str] = OMIT,
        input_backend: typing.Optional[AudioBackend] = OMIT,
        output_device_name: typing.Optional[str] = OMIT,
        output_backend: typing.Optional[AudioBackend] = OMIT,
        input_device_id: typing.Optional[int] = OMIT,
        output_device_id: typing.Optional[int] = OMIT,
        sample_rate: typing.Optional[int] = OMIT,
        frame_size: typing.Optional[int] = OMIT,
        backend: typing.Optional[AudioBackend] = OMIT,
        auto_correct: typing.Optional[bool] = OMIT,
        formant_preserve: typing.Optional[bool] = OMIT,
        scale: typing.Optional[ScaleConfig] = OMIT,
        minimize_latency: typing.Optional[bool] = OMIT,
        realtime_schedule: typing.Optional[bool] = OMIT,
        exclusive_mode: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StartNativeAudioResponse:
        """
        Parameters
        ----------
        input_device_name : typing.Optional[str]

        input_backend : typing.Optional[AudioBackend]

        output_device_name : typing.Optional[str]

        output_backend : typing.Optional[AudioBackend]

        input_device_id : typing.Optional[int]

        output_device_id : typing.Optional[int]

        sample_rate : typing.Optional[int]

        frame_size : typing.Optional[int]

        backend : typing.Optional[AudioBackend]

        auto_correct : typing.Optional[bool]

        formant_preserve : typing.Optional[bool]

        scale : typing.Optional[ScaleConfig]

        minimize_latency : typing.Optional[bool]

        realtime_schedule : typing.Optional[bool]

        exclusive_mode : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StartNativeAudioResponse
            Started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.audio_native.start_native_audio()


        asyncio.run(main())
        """
        _response = await self._raw_client.start_native_audio(
            input_device_name=input_device_name,
            input_backend=input_backend,
            output_device_name=output_device_name,
            output_backend=output_backend,
            input_device_id=input_device_id,
            output_device_id=output_device_id,
            sample_rate=sample_rate,
            frame_size=frame_size,
            backend=backend,
            auto_correct=auto_correct,
            formant_preserve=formant_preserve,
            scale=scale,
            minimize_latency=minimize_latency,
            realtime_schedule=realtime_schedule,
            exclusive_mode=exclusive_mode,
            request_options=request_options,
        )
        return _response.data

    async def stop_native_audio(self, *, request_options: typing.Optional[RequestOptions] = None) -> Success:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Stopped

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.audio_native.stop_native_audio()


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_native_audio(request_options=request_options)
        return _response.data

    async def get_native_audio_metrics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetNativeAudioMetricsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetNativeAudioMetricsResponse
            Metrics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.audio_native.get_native_audio_metrics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_native_audio_metrics(request_options=request_options)
        return _response.data

    async def set_native_audio_scale(
        self,
        *,
        key_index: int,
        intervals: typing.Optional[typing.Sequence[int]] = OMIT,
        amount: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Success:
        """
        Parameters
        ----------
        key_index : int

        intervals : typing.Optional[typing.Sequence[int]]

        amount : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.audio_native.set_native_audio_scale(
                key_index=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_native_audio_scale(
            key_index=key_index, intervals=intervals, amount=amount, request_options=request_options
        )
        return _response.data

    async def set_native_audio_autocorrect(
        self,
        *,
        enabled: typing.Optional[bool] = OMIT,
        formant_preserve: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Success:
        """
        Parameters
        ----------
        enabled : typing.Optional[bool]

        formant_preserve : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.audio_native.set_native_audio_autocorrect()


        asyncio.run(main())
        """
        _response = await self._raw_client.set_native_audio_autocorrect(
            enabled=enabled, formant_preserve=formant_preserve, request_options=request_options
        )
        return _response.data

    async def set_native_audio_fx_chain(
        self,
        *,
        items: typing.Optional[typing.Sequence[SetNativeAudioFxChainRequestItemsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SetNativeAudioFxChainResponse:
        """
        Parameters
        ----------
        items : typing.Optional[typing.Sequence[SetNativeAudioFxChainRequestItemsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SetNativeAudioFxChainResponse
            Chain applied

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.audio_native.set_native_audio_fx_chain()


        asyncio.run(main())
        """
        _response = await self._raw_client.set_native_audio_fx_chain(items=items, request_options=request_options)
        return _response.data
