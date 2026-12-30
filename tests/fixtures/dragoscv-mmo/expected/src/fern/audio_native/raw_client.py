

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..types.audio_backend import AudioBackend
from ..types.error import Error
from ..types.scale_config import ScaleConfig
from ..types.success import Success
from .types.get_native_audio_info_response import GetNativeAudioInfoResponse
from .types.get_native_audio_metrics_response import GetNativeAudioMetricsResponse
from .types.list_native_audio_devices_request_refresh import ListNativeAudioDevicesRequestRefresh
from .types.list_native_audio_devices_response import ListNativeAudioDevicesResponse
from .types.probe_native_audio_response import ProbeNativeAudioResponse
from .types.set_native_audio_fx_chain_request_items_item import SetNativeAudioFxChainRequestItemsItem
from .types.set_native_audio_fx_chain_response import SetNativeAudioFxChainResponse
from .types.start_native_audio_response import StartNativeAudioResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAudioNativeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def probe_native_audio(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProbeNativeAudioResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProbeNativeAudioResponse]
            Beacon
        """
        _response = self._client_wrapper.httpx_client.request(
            "audio/native/probe",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProbeNativeAudioResponse,
                    parse_obj_as(
                        type_=ProbeNativeAudioResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_native_audio_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetNativeAudioInfoResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetNativeAudioInfoResponse]
            Engine info
        """
        _response = self._client_wrapper.httpx_client.request(
            "audio/native/info",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetNativeAudioInfoResponse,
                    parse_obj_as(
                        type_=GetNativeAudioInfoResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_native_audio_devices(
        self,
        *,
        backend: typing.Optional[AudioBackend] = None,
        refresh: typing.Optional[ListNativeAudioDevicesRequestRefresh] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListNativeAudioDevicesResponse]:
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
        HttpResponse[ListNativeAudioDevicesResponse]
            Devices
        """
        _response = self._client_wrapper.httpx_client.request(
            "audio/native/devices",
            method="GET",
            params={
                "backend": backend,
                "refresh": refresh,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListNativeAudioDevicesResponse,
                    parse_obj_as(
                        type_=ListNativeAudioDevicesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[StartNativeAudioResponse]:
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
        HttpResponse[StartNativeAudioResponse]
            Started
        """
        _response = self._client_wrapper.httpx_client.request(
            "audio/native/start",
            method="POST",
            json={
                "inputDeviceName": input_device_name,
                "inputBackend": input_backend,
                "outputDeviceName": output_device_name,
                "outputBackend": output_backend,
                "inputDeviceId": input_device_id,
                "outputDeviceId": output_device_id,
                "sampleRate": sample_rate,
                "frameSize": frame_size,
                "backend": backend,
                "autoCorrect": auto_correct,
                "formantPreserve": formant_preserve,
                "scale": convert_and_respect_annotation_metadata(
                    object_=scale, annotation=ScaleConfig, direction="write"
                ),
                "minimizeLatency": minimize_latency,
                "realtimeSchedule": realtime_schedule,
                "exclusiveMode": exclusive_mode,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StartNativeAudioResponse,
                    parse_obj_as(
                        type_=StartNativeAudioResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def stop_native_audio(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Success]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Success]
            Stopped
        """
        _response = self._client_wrapper.httpx_client.request(
            "audio/native/stop",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Success,
                    parse_obj_as(
                        type_=Success,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_native_audio_metrics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetNativeAudioMetricsResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetNativeAudioMetricsResponse]
            Metrics
        """
        _response = self._client_wrapper.httpx_client.request(
            "audio/native/metrics",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetNativeAudioMetricsResponse,
                    parse_obj_as(
                        type_=GetNativeAudioMetricsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def set_native_audio_scale(
        self,
        *,
        key_index: int,
        intervals: typing.Optional[typing.Sequence[int]] = OMIT,
        amount: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Success]:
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
        HttpResponse[Success]
            Updated
        """
        _response = self._client_wrapper.httpx_client.request(
            "audio/native/scale",
            method="POST",
            json={
                "keyIndex": key_index,
                "intervals": intervals,
                "amount": amount,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Success,
                    parse_obj_as(
                        type_=Success,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def set_native_audio_autocorrect(
        self,
        *,
        enabled: typing.Optional[bool] = OMIT,
        formant_preserve: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Success]:
        """
        Parameters
        ----------
        enabled : typing.Optional[bool]

        formant_preserve : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Success]
            Updated
        """
        _response = self._client_wrapper.httpx_client.request(
            "audio/native/autocorrect",
            method="POST",
            json={
                "enabled": enabled,
                "formantPreserve": formant_preserve,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Success,
                    parse_obj_as(
                        type_=Success,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def set_native_audio_fx_chain(
        self,
        *,
        items: typing.Optional[typing.Sequence[SetNativeAudioFxChainRequestItemsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SetNativeAudioFxChainResponse]:
        """
        Parameters
        ----------
        items : typing.Optional[typing.Sequence[SetNativeAudioFxChainRequestItemsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SetNativeAudioFxChainResponse]
            Chain applied
        """
        _response = self._client_wrapper.httpx_client.request(
            "audio/native/chain",
            method="POST",
            json={
                "items": convert_and_respect_annotation_metadata(
                    object_=items, annotation=typing.Sequence[SetNativeAudioFxChainRequestItemsItem], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SetNativeAudioFxChainResponse,
                    parse_obj_as(
                        type_=SetNativeAudioFxChainResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawAudioNativeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def probe_native_audio(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProbeNativeAudioResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProbeNativeAudioResponse]
            Beacon
        """
        _response = await self._client_wrapper.httpx_client.request(
            "audio/native/probe",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProbeNativeAudioResponse,
                    parse_obj_as(
                        type_=ProbeNativeAudioResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_native_audio_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetNativeAudioInfoResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetNativeAudioInfoResponse]
            Engine info
        """
        _response = await self._client_wrapper.httpx_client.request(
            "audio/native/info",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetNativeAudioInfoResponse,
                    parse_obj_as(
                        type_=GetNativeAudioInfoResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_native_audio_devices(
        self,
        *,
        backend: typing.Optional[AudioBackend] = None,
        refresh: typing.Optional[ListNativeAudioDevicesRequestRefresh] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListNativeAudioDevicesResponse]:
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
        AsyncHttpResponse[ListNativeAudioDevicesResponse]
            Devices
        """
        _response = await self._client_wrapper.httpx_client.request(
            "audio/native/devices",
            method="GET",
            params={
                "backend": backend,
                "refresh": refresh,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListNativeAudioDevicesResponse,
                    parse_obj_as(
                        type_=ListNativeAudioDevicesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[StartNativeAudioResponse]:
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
        AsyncHttpResponse[StartNativeAudioResponse]
            Started
        """
        _response = await self._client_wrapper.httpx_client.request(
            "audio/native/start",
            method="POST",
            json={
                "inputDeviceName": input_device_name,
                "inputBackend": input_backend,
                "outputDeviceName": output_device_name,
                "outputBackend": output_backend,
                "inputDeviceId": input_device_id,
                "outputDeviceId": output_device_id,
                "sampleRate": sample_rate,
                "frameSize": frame_size,
                "backend": backend,
                "autoCorrect": auto_correct,
                "formantPreserve": formant_preserve,
                "scale": convert_and_respect_annotation_metadata(
                    object_=scale, annotation=ScaleConfig, direction="write"
                ),
                "minimizeLatency": minimize_latency,
                "realtimeSchedule": realtime_schedule,
                "exclusiveMode": exclusive_mode,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StartNativeAudioResponse,
                    parse_obj_as(
                        type_=StartNativeAudioResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def stop_native_audio(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Success]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Success]
            Stopped
        """
        _response = await self._client_wrapper.httpx_client.request(
            "audio/native/stop",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Success,
                    parse_obj_as(
                        type_=Success,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_native_audio_metrics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetNativeAudioMetricsResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetNativeAudioMetricsResponse]
            Metrics
        """
        _response = await self._client_wrapper.httpx_client.request(
            "audio/native/metrics",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetNativeAudioMetricsResponse,
                    parse_obj_as(
                        type_=GetNativeAudioMetricsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def set_native_audio_scale(
        self,
        *,
        key_index: int,
        intervals: typing.Optional[typing.Sequence[int]] = OMIT,
        amount: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Success]:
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
        AsyncHttpResponse[Success]
            Updated
        """
        _response = await self._client_wrapper.httpx_client.request(
            "audio/native/scale",
            method="POST",
            json={
                "keyIndex": key_index,
                "intervals": intervals,
                "amount": amount,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Success,
                    parse_obj_as(
                        type_=Success,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def set_native_audio_autocorrect(
        self,
        *,
        enabled: typing.Optional[bool] = OMIT,
        formant_preserve: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Success]:
        """
        Parameters
        ----------
        enabled : typing.Optional[bool]

        formant_preserve : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Success]
            Updated
        """
        _response = await self._client_wrapper.httpx_client.request(
            "audio/native/autocorrect",
            method="POST",
            json={
                "enabled": enabled,
                "formantPreserve": formant_preserve,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Success,
                    parse_obj_as(
                        type_=Success,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def set_native_audio_fx_chain(
        self,
        *,
        items: typing.Optional[typing.Sequence[SetNativeAudioFxChainRequestItemsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SetNativeAudioFxChainResponse]:
        """
        Parameters
        ----------
        items : typing.Optional[typing.Sequence[SetNativeAudioFxChainRequestItemsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SetNativeAudioFxChainResponse]
            Chain applied
        """
        _response = await self._client_wrapper.httpx_client.request(
            "audio/native/chain",
            method="POST",
            json={
                "items": convert_and_respect_annotation_metadata(
                    object_=items, annotation=typing.Sequence[SetNativeAudioFxChainRequestItemsItem], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SetNativeAudioFxChainResponse,
                    parse_obj_as(
                        type_=SetNativeAudioFxChainResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
