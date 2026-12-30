

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.dataset_sample_counts import DatasetSampleCounts
from ..types.generated_signal import GeneratedSignal
from ..types.generator_config import GeneratorConfig
from ..types.generator_config_cp_mode import GeneratorConfigCpMode
from ..types.generator_config_length_mode import GeneratorConfigLengthMode
from ..types.generator_config_multitone_phase import GeneratorConfigMultitonePhase
from ..types.generator_config_payload_mode import GeneratorConfigPayloadMode
from ..types.generator_config_pilot_mode import GeneratorConfigPilotMode
from ..types.generator_config_version import GeneratorConfigVersion
from ..types.generator_config_waveform import GeneratorConfigWaveform
from ..types.generator_dataset_response import GeneratorDatasetResponse
from ..types.generator_preset import GeneratorPreset
from ..types.http_validation_error import HttpValidationError
from ..types.pa_input_dataset import PaInputDataset
from ..types.signal_dataset import SignalDataset
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSignalGeneratorClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def dataset_download(
        self,
        dataset_id: str,
        *,
        version: typing.Optional[str] = None,
        collection: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Any]:
        """
        Parameters
        ----------
        dataset_id : str

        version : typing.Optional[str]

        collection : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/{encode_path_param(dataset_id)}/download",
            method="GET",
            params={
                "version": version,
                "collection": collection,
            },
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def counts(
        self,
        dataset_id: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DatasetSampleCounts]:
        """
        Parameters
        ----------
        dataset_id : str

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DatasetSampleCounts]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/{encode_path_param(dataset_id)}/sample-counts",
            method="GET",
            params={
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DatasetSampleCounts,
                    parse_obj_as(
                        type_=DatasetSampleCounts,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def generate_batch(
        self,
        *,
        configs: typing.Sequence[GeneratorConfig],
        dataset_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[PaInputDataset]]:
        """
        Parameters
        ----------
        configs : typing.Sequence[GeneratorConfig]

        dataset_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[PaInputDataset]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/signal-generator/batches",
            method="POST",
            json={
                "configs": convert_and_respect_annotation_metadata(
                    object_=configs, annotation=typing.Sequence[GeneratorConfig], direction="write"
                ),
                "dataset_name": dataset_name,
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
                    typing.List[PaInputDataset],
                    parse_obj_as(
                        type_=typing.List[PaInputDataset],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def signal_dataset(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SignalDataset]:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SignalDataset]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/datasets/{encode_path_param(dataset_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignalDataset,
                    parse_obj_as(
                        type_=SignalDataset,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def archive_signal_dataset(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SignalDataset]:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SignalDataset]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/datasets/{encode_path_param(dataset_id)}/archive",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignalDataset,
                    parse_obj_as(
                        type_=SignalDataset,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def signal_dataset_download(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/datasets/{encode_path_param(dataset_id)}/download",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def restore_signal_dataset(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SignalDataset]:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SignalDataset]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/datasets/{encode_path_param(dataset_id)}/restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignalDataset,
                    parse_obj_as(
                        type_=SignalDataset,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def list_presets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[GeneratorPreset]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[GeneratorPreset]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/signal-generator/presets",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GeneratorPreset],
                    parse_obj_as(
                        type_=typing.List[GeneratorPreset],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def inputs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[PaInputDataset]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[PaInputDataset]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/signal-generator/signals",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PaInputDataset],
                    parse_obj_as(
                        type_=typing.List[PaInputDataset],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def generate(
        self,
        *,
        bandwidth_hz: typing.Optional[float] = OMIT,
        burst_off_samples: typing.Optional[int] = OMIT,
        burst_on_samples: typing.Optional[int] = OMIT,
        burst_ramp_samples: typing.Optional[int] = OMIT,
        carrier_frequency_hz: typing.Optional[float] = OMIT,
        channel_gap_bins: typing.Optional[int] = OMIT,
        channel_modulations: typing.Optional[typing.Sequence[int]] = OMIT,
        channel_power_db: typing.Optional[typing.Sequence[float]] = OMIT,
        channel_subcarriers: typing.Optional[typing.Sequence[int]] = OMIT,
        clip_db: typing.Optional[float] = OMIT,
        cp_mode: typing.Optional[GeneratorConfigCpMode] = OMIT,
        cp_samples: typing.Optional[int] = OMIT,
        dc_i: typing.Optional[float] = OMIT,
        dc_null: typing.Optional[bool] = OMIT,
        dc_q: typing.Optional[float] = OMIT,
        dft_spreading: typing.Optional[bool] = OMIT,
        duration_ms: typing.Optional[float] = OMIT,
        fft_size: typing.Optional[int] = OMIT,
        filter_enabled: typing.Optional[bool] = OMIT,
        frequency_offset_hz: typing.Optional[float] = OMIT,
        fsk_deviation_hz: typing.Optional[float] = OMIT,
        gaussian_bt: typing.Optional[float] = OMIT,
        iq_gain_db: typing.Optional[float] = OMIT,
        iq_phase_deg: typing.Optional[float] = OMIT,
        length_mode: typing.Optional[GeneratorConfigLengthMode] = OMIT,
        modulation_order: typing.Optional[int] = OMIT,
        multitone_phase: typing.Optional[GeneratorConfigMultitonePhase] = OMIT,
        n_samples: typing.Optional[int] = OMIT,
        oversampling: typing.Optional[int] = OMIT,
        payload_bits: typing.Optional[str] = OMIT,
        payload_mode: typing.Optional[GeneratorConfigPayloadMode] = OMIT,
        phase_noise_rms_deg: typing.Optional[float] = OMIT,
        phase_offset_deg: typing.Optional[float] = OMIT,
        pilot_boost_db: typing.Optional[float] = OMIT,
        pilot_indices: typing.Optional[typing.Sequence[int]] = OMIT,
        pilot_mode: typing.Optional[GeneratorConfigPilotMode] = OMIT,
        pilot_spacing: typing.Optional[int] = OMIT,
        preset_id: typing.Optional[str] = OMIT,
        psk_order: typing.Optional[int] = OMIT,
        rms: typing.Optional[float] = OMIT,
        rrc_rolloff: typing.Optional[float] = OMIT,
        rrc_span_symbols: typing.Optional[int] = OMIT,
        sample_rate_hz: typing.Optional[float] = OMIT,
        samples_per_symbol: typing.Optional[int] = OMIT,
        seed: typing.Optional[int] = OMIT,
        shared_channel_settings: typing.Optional[bool] = OMIT,
        snr_db: typing.Optional[float] = OMIT,
        tone_count: typing.Optional[int] = OMIT,
        tone_frequency_hz: typing.Optional[float] = OMIT,
        version: typing.Optional[GeneratorConfigVersion] = OMIT,
        waveform: typing.Optional[GeneratorConfigWaveform] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GeneratedSignal]:
        """
        Parameters
        ----------
        bandwidth_hz : typing.Optional[float]

        burst_off_samples : typing.Optional[int]

        burst_on_samples : typing.Optional[int]

        burst_ramp_samples : typing.Optional[int]

        carrier_frequency_hz : typing.Optional[float]

        channel_gap_bins : typing.Optional[int]

        channel_modulations : typing.Optional[typing.Sequence[int]]

        channel_power_db : typing.Optional[typing.Sequence[float]]

        channel_subcarriers : typing.Optional[typing.Sequence[int]]

        clip_db : typing.Optional[float]

        cp_mode : typing.Optional[GeneratorConfigCpMode]

        cp_samples : typing.Optional[int]

        dc_i : typing.Optional[float]

        dc_null : typing.Optional[bool]

        dc_q : typing.Optional[float]

        dft_spreading : typing.Optional[bool]

        duration_ms : typing.Optional[float]

        fft_size : typing.Optional[int]

        filter_enabled : typing.Optional[bool]

        frequency_offset_hz : typing.Optional[float]

        fsk_deviation_hz : typing.Optional[float]

        gaussian_bt : typing.Optional[float]

        iq_gain_db : typing.Optional[float]

        iq_phase_deg : typing.Optional[float]

        length_mode : typing.Optional[GeneratorConfigLengthMode]

        modulation_order : typing.Optional[int]

        multitone_phase : typing.Optional[GeneratorConfigMultitonePhase]

        n_samples : typing.Optional[int]

        oversampling : typing.Optional[int]

        payload_bits : typing.Optional[str]

        payload_mode : typing.Optional[GeneratorConfigPayloadMode]

        phase_noise_rms_deg : typing.Optional[float]

        phase_offset_deg : typing.Optional[float]

        pilot_boost_db : typing.Optional[float]

        pilot_indices : typing.Optional[typing.Sequence[int]]

        pilot_mode : typing.Optional[GeneratorConfigPilotMode]

        pilot_spacing : typing.Optional[int]

        preset_id : typing.Optional[str]

        psk_order : typing.Optional[int]

        rms : typing.Optional[float]

        rrc_rolloff : typing.Optional[float]

        rrc_span_symbols : typing.Optional[int]

        sample_rate_hz : typing.Optional[float]

        samples_per_symbol : typing.Optional[int]

        seed : typing.Optional[int]

        shared_channel_settings : typing.Optional[bool]

        snr_db : typing.Optional[float]

        tone_count : typing.Optional[int]

        tone_frequency_hz : typing.Optional[float]

        version : typing.Optional[GeneratorConfigVersion]

        waveform : typing.Optional[GeneratorConfigWaveform]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GeneratedSignal]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/signal-generator/signals",
            method="POST",
            json={
                "bandwidth_hz": bandwidth_hz,
                "burst_off_samples": burst_off_samples,
                "burst_on_samples": burst_on_samples,
                "burst_ramp_samples": burst_ramp_samples,
                "carrier_frequency_hz": carrier_frequency_hz,
                "channel_gap_bins": channel_gap_bins,
                "channel_modulations": channel_modulations,
                "channel_power_db": channel_power_db,
                "channel_subcarriers": channel_subcarriers,
                "clip_db": clip_db,
                "cp_mode": cp_mode,
                "cp_samples": cp_samples,
                "dc_i": dc_i,
                "dc_null": dc_null,
                "dc_q": dc_q,
                "dft_spreading": dft_spreading,
                "duration_ms": duration_ms,
                "fft_size": fft_size,
                "filter_enabled": filter_enabled,
                "frequency_offset_hz": frequency_offset_hz,
                "fsk_deviation_hz": fsk_deviation_hz,
                "gaussian_bt": gaussian_bt,
                "iq_gain_db": iq_gain_db,
                "iq_phase_deg": iq_phase_deg,
                "length_mode": length_mode,
                "modulation_order": modulation_order,
                "multitone_phase": multitone_phase,
                "n_samples": n_samples,
                "oversampling": oversampling,
                "payload_bits": payload_bits,
                "payload_mode": payload_mode,
                "phase_noise_rms_deg": phase_noise_rms_deg,
                "phase_offset_deg": phase_offset_deg,
                "pilot_boost_db": pilot_boost_db,
                "pilot_indices": pilot_indices,
                "pilot_mode": pilot_mode,
                "pilot_spacing": pilot_spacing,
                "preset_id": preset_id,
                "psk_order": psk_order,
                "rms": rms,
                "rrc_rolloff": rrc_rolloff,
                "rrc_span_symbols": rrc_span_symbols,
                "sample_rate_hz": sample_rate_hz,
                "samples_per_symbol": samples_per_symbol,
                "seed": seed,
                "shared_channel_settings": shared_channel_settings,
                "snr_db": snr_db,
                "tone_count": tone_count,
                "tone_frequency_hz": tone_frequency_hz,
                "version": version,
                "waveform": waveform,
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
                    GeneratedSignal,
                    parse_obj_as(
                        type_=GeneratedSignal,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def get(
        self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GeneratedSignal]:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GeneratedSignal]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/signals/{encode_path_param(signal_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GeneratedSignal,
                    parse_obj_as(
                        type_=GeneratedSignal,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def archive(
        self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/signals/{encode_path_param(signal_id)}/archive",
            method="POST",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def dataset(
        self,
        signal_id: str,
        *,
        dataset_id: str,
        am_pm: typing.Optional[float] = OMIT,
        compression: typing.Optional[float] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        guard_samples: typing.Optional[int] = OMIT,
        memory: typing.Optional[float] = OMIT,
        noise_db: typing.Optional[float] = OMIT,
        pa_gain: typing.Optional[float] = OMIT,
        train_ratio: typing.Optional[float] = OMIT,
        val_ratio: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GeneratorDatasetResponse]:
        """
        Parameters
        ----------
        signal_id : str

        dataset_id : str

        am_pm : typing.Optional[float]

        compression : typing.Optional[float]

        display_name : typing.Optional[str]

        guard_samples : typing.Optional[int]

        memory : typing.Optional[float]

        noise_db : typing.Optional[float]

        pa_gain : typing.Optional[float]

        train_ratio : typing.Optional[float]

        val_ratio : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GeneratorDatasetResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/signals/{encode_path_param(signal_id)}/dataset",
            method="POST",
            json={
                "am_pm": am_pm,
                "compression": compression,
                "dataset_id": dataset_id,
                "display_name": display_name,
                "guard_samples": guard_samples,
                "memory": memory,
                "noise_db": noise_db,
                "pa_gain": pa_gain,
                "train_ratio": train_ratio,
                "val_ratio": val_ratio,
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
                    GeneratorDatasetResponse,
                    parse_obj_as(
                        type_=GeneratorDatasetResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def download(
        self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/signals/{encode_path_param(signal_id)}/download",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def input_csv(
        self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/signals/{encode_path_param(signal_id)}/input.csv",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def metadata(
        self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/signals/{encode_path_param(signal_id)}/metadata.json",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def restore(
        self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PaInputDataset]:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaInputDataset]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/signals/{encode_path_param(signal_id)}/restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaInputDataset,
                    parse_obj_as(
                        type_=PaInputDataset,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def validate(
        self,
        *,
        bandwidth_hz: typing.Optional[float] = OMIT,
        burst_off_samples: typing.Optional[int] = OMIT,
        burst_on_samples: typing.Optional[int] = OMIT,
        burst_ramp_samples: typing.Optional[int] = OMIT,
        carrier_frequency_hz: typing.Optional[float] = OMIT,
        channel_gap_bins: typing.Optional[int] = OMIT,
        channel_modulations: typing.Optional[typing.Sequence[int]] = OMIT,
        channel_power_db: typing.Optional[typing.Sequence[float]] = OMIT,
        channel_subcarriers: typing.Optional[typing.Sequence[int]] = OMIT,
        clip_db: typing.Optional[float] = OMIT,
        cp_mode: typing.Optional[GeneratorConfigCpMode] = OMIT,
        cp_samples: typing.Optional[int] = OMIT,
        dc_i: typing.Optional[float] = OMIT,
        dc_null: typing.Optional[bool] = OMIT,
        dc_q: typing.Optional[float] = OMIT,
        dft_spreading: typing.Optional[bool] = OMIT,
        duration_ms: typing.Optional[float] = OMIT,
        fft_size: typing.Optional[int] = OMIT,
        filter_enabled: typing.Optional[bool] = OMIT,
        frequency_offset_hz: typing.Optional[float] = OMIT,
        fsk_deviation_hz: typing.Optional[float] = OMIT,
        gaussian_bt: typing.Optional[float] = OMIT,
        iq_gain_db: typing.Optional[float] = OMIT,
        iq_phase_deg: typing.Optional[float] = OMIT,
        length_mode: typing.Optional[GeneratorConfigLengthMode] = OMIT,
        modulation_order: typing.Optional[int] = OMIT,
        multitone_phase: typing.Optional[GeneratorConfigMultitonePhase] = OMIT,
        n_samples: typing.Optional[int] = OMIT,
        oversampling: typing.Optional[int] = OMIT,
        payload_bits: typing.Optional[str] = OMIT,
        payload_mode: typing.Optional[GeneratorConfigPayloadMode] = OMIT,
        phase_noise_rms_deg: typing.Optional[float] = OMIT,
        phase_offset_deg: typing.Optional[float] = OMIT,
        pilot_boost_db: typing.Optional[float] = OMIT,
        pilot_indices: typing.Optional[typing.Sequence[int]] = OMIT,
        pilot_mode: typing.Optional[GeneratorConfigPilotMode] = OMIT,
        pilot_spacing: typing.Optional[int] = OMIT,
        preset_id: typing.Optional[str] = OMIT,
        psk_order: typing.Optional[int] = OMIT,
        rms: typing.Optional[float] = OMIT,
        rrc_rolloff: typing.Optional[float] = OMIT,
        rrc_span_symbols: typing.Optional[int] = OMIT,
        sample_rate_hz: typing.Optional[float] = OMIT,
        samples_per_symbol: typing.Optional[int] = OMIT,
        seed: typing.Optional[int] = OMIT,
        shared_channel_settings: typing.Optional[bool] = OMIT,
        snr_db: typing.Optional[float] = OMIT,
        tone_count: typing.Optional[int] = OMIT,
        tone_frequency_hz: typing.Optional[float] = OMIT,
        version: typing.Optional[GeneratorConfigVersion] = OMIT,
        waveform: typing.Optional[GeneratorConfigWaveform] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GeneratorConfig]:
        """
        Parameters
        ----------
        bandwidth_hz : typing.Optional[float]

        burst_off_samples : typing.Optional[int]

        burst_on_samples : typing.Optional[int]

        burst_ramp_samples : typing.Optional[int]

        carrier_frequency_hz : typing.Optional[float]

        channel_gap_bins : typing.Optional[int]

        channel_modulations : typing.Optional[typing.Sequence[int]]

        channel_power_db : typing.Optional[typing.Sequence[float]]

        channel_subcarriers : typing.Optional[typing.Sequence[int]]

        clip_db : typing.Optional[float]

        cp_mode : typing.Optional[GeneratorConfigCpMode]

        cp_samples : typing.Optional[int]

        dc_i : typing.Optional[float]

        dc_null : typing.Optional[bool]

        dc_q : typing.Optional[float]

        dft_spreading : typing.Optional[bool]

        duration_ms : typing.Optional[float]

        fft_size : typing.Optional[int]

        filter_enabled : typing.Optional[bool]

        frequency_offset_hz : typing.Optional[float]

        fsk_deviation_hz : typing.Optional[float]

        gaussian_bt : typing.Optional[float]

        iq_gain_db : typing.Optional[float]

        iq_phase_deg : typing.Optional[float]

        length_mode : typing.Optional[GeneratorConfigLengthMode]

        modulation_order : typing.Optional[int]

        multitone_phase : typing.Optional[GeneratorConfigMultitonePhase]

        n_samples : typing.Optional[int]

        oversampling : typing.Optional[int]

        payload_bits : typing.Optional[str]

        payload_mode : typing.Optional[GeneratorConfigPayloadMode]

        phase_noise_rms_deg : typing.Optional[float]

        phase_offset_deg : typing.Optional[float]

        pilot_boost_db : typing.Optional[float]

        pilot_indices : typing.Optional[typing.Sequence[int]]

        pilot_mode : typing.Optional[GeneratorConfigPilotMode]

        pilot_spacing : typing.Optional[int]

        preset_id : typing.Optional[str]

        psk_order : typing.Optional[int]

        rms : typing.Optional[float]

        rrc_rolloff : typing.Optional[float]

        rrc_span_symbols : typing.Optional[int]

        sample_rate_hz : typing.Optional[float]

        samples_per_symbol : typing.Optional[int]

        seed : typing.Optional[int]

        shared_channel_settings : typing.Optional[bool]

        snr_db : typing.Optional[float]

        tone_count : typing.Optional[int]

        tone_frequency_hz : typing.Optional[float]

        version : typing.Optional[GeneratorConfigVersion]

        waveform : typing.Optional[GeneratorConfigWaveform]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GeneratorConfig]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/signal-generator/validate",
            method="POST",
            json={
                "bandwidth_hz": bandwidth_hz,
                "burst_off_samples": burst_off_samples,
                "burst_on_samples": burst_on_samples,
                "burst_ramp_samples": burst_ramp_samples,
                "carrier_frequency_hz": carrier_frequency_hz,
                "channel_gap_bins": channel_gap_bins,
                "channel_modulations": channel_modulations,
                "channel_power_db": channel_power_db,
                "channel_subcarriers": channel_subcarriers,
                "clip_db": clip_db,
                "cp_mode": cp_mode,
                "cp_samples": cp_samples,
                "dc_i": dc_i,
                "dc_null": dc_null,
                "dc_q": dc_q,
                "dft_spreading": dft_spreading,
                "duration_ms": duration_ms,
                "fft_size": fft_size,
                "filter_enabled": filter_enabled,
                "frequency_offset_hz": frequency_offset_hz,
                "fsk_deviation_hz": fsk_deviation_hz,
                "gaussian_bt": gaussian_bt,
                "iq_gain_db": iq_gain_db,
                "iq_phase_deg": iq_phase_deg,
                "length_mode": length_mode,
                "modulation_order": modulation_order,
                "multitone_phase": multitone_phase,
                "n_samples": n_samples,
                "oversampling": oversampling,
                "payload_bits": payload_bits,
                "payload_mode": payload_mode,
                "phase_noise_rms_deg": phase_noise_rms_deg,
                "phase_offset_deg": phase_offset_deg,
                "pilot_boost_db": pilot_boost_db,
                "pilot_indices": pilot_indices,
                "pilot_mode": pilot_mode,
                "pilot_spacing": pilot_spacing,
                "preset_id": preset_id,
                "psk_order": psk_order,
                "rms": rms,
                "rrc_rolloff": rrc_rolloff,
                "rrc_span_symbols": rrc_span_symbols,
                "sample_rate_hz": sample_rate_hz,
                "samples_per_symbol": samples_per_symbol,
                "seed": seed,
                "shared_channel_settings": shared_channel_settings,
                "snr_db": snr_db,
                "tone_count": tone_count,
                "tone_frequency_hz": tone_frequency_hz,
                "version": version,
                "waveform": waveform,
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
                    GeneratorConfig,
                    parse_obj_as(
                        type_=GeneratorConfig,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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


class AsyncRawSignalGeneratorClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def dataset_download(
        self,
        dataset_id: str,
        *,
        version: typing.Optional[str] = None,
        collection: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Parameters
        ----------
        dataset_id : str

        version : typing.Optional[str]

        collection : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/{encode_path_param(dataset_id)}/download",
            method="GET",
            params={
                "version": version,
                "collection": collection,
            },
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def counts(
        self,
        dataset_id: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DatasetSampleCounts]:
        """
        Parameters
        ----------
        dataset_id : str

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DatasetSampleCounts]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/datasets/{encode_path_param(dataset_id)}/sample-counts",
            method="GET",
            params={
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DatasetSampleCounts,
                    parse_obj_as(
                        type_=DatasetSampleCounts,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def generate_batch(
        self,
        *,
        configs: typing.Sequence[GeneratorConfig],
        dataset_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[PaInputDataset]]:
        """
        Parameters
        ----------
        configs : typing.Sequence[GeneratorConfig]

        dataset_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[PaInputDataset]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/signal-generator/batches",
            method="POST",
            json={
                "configs": convert_and_respect_annotation_metadata(
                    object_=configs, annotation=typing.Sequence[GeneratorConfig], direction="write"
                ),
                "dataset_name": dataset_name,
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
                    typing.List[PaInputDataset],
                    parse_obj_as(
                        type_=typing.List[PaInputDataset],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def signal_dataset(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SignalDataset]:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SignalDataset]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/datasets/{encode_path_param(dataset_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignalDataset,
                    parse_obj_as(
                        type_=SignalDataset,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def archive_signal_dataset(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SignalDataset]:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SignalDataset]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/datasets/{encode_path_param(dataset_id)}/archive",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignalDataset,
                    parse_obj_as(
                        type_=SignalDataset,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def signal_dataset_download(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/datasets/{encode_path_param(dataset_id)}/download",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def restore_signal_dataset(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SignalDataset]:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SignalDataset]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/datasets/{encode_path_param(dataset_id)}/restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignalDataset,
                    parse_obj_as(
                        type_=SignalDataset,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def list_presets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[GeneratorPreset]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[GeneratorPreset]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/signal-generator/presets",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GeneratorPreset],
                    parse_obj_as(
                        type_=typing.List[GeneratorPreset],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def inputs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[PaInputDataset]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[PaInputDataset]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/signal-generator/signals",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PaInputDataset],
                    parse_obj_as(
                        type_=typing.List[PaInputDataset],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def generate(
        self,
        *,
        bandwidth_hz: typing.Optional[float] = OMIT,
        burst_off_samples: typing.Optional[int] = OMIT,
        burst_on_samples: typing.Optional[int] = OMIT,
        burst_ramp_samples: typing.Optional[int] = OMIT,
        carrier_frequency_hz: typing.Optional[float] = OMIT,
        channel_gap_bins: typing.Optional[int] = OMIT,
        channel_modulations: typing.Optional[typing.Sequence[int]] = OMIT,
        channel_power_db: typing.Optional[typing.Sequence[float]] = OMIT,
        channel_subcarriers: typing.Optional[typing.Sequence[int]] = OMIT,
        clip_db: typing.Optional[float] = OMIT,
        cp_mode: typing.Optional[GeneratorConfigCpMode] = OMIT,
        cp_samples: typing.Optional[int] = OMIT,
        dc_i: typing.Optional[float] = OMIT,
        dc_null: typing.Optional[bool] = OMIT,
        dc_q: typing.Optional[float] = OMIT,
        dft_spreading: typing.Optional[bool] = OMIT,
        duration_ms: typing.Optional[float] = OMIT,
        fft_size: typing.Optional[int] = OMIT,
        filter_enabled: typing.Optional[bool] = OMIT,
        frequency_offset_hz: typing.Optional[float] = OMIT,
        fsk_deviation_hz: typing.Optional[float] = OMIT,
        gaussian_bt: typing.Optional[float] = OMIT,
        iq_gain_db: typing.Optional[float] = OMIT,
        iq_phase_deg: typing.Optional[float] = OMIT,
        length_mode: typing.Optional[GeneratorConfigLengthMode] = OMIT,
        modulation_order: typing.Optional[int] = OMIT,
        multitone_phase: typing.Optional[GeneratorConfigMultitonePhase] = OMIT,
        n_samples: typing.Optional[int] = OMIT,
        oversampling: typing.Optional[int] = OMIT,
        payload_bits: typing.Optional[str] = OMIT,
        payload_mode: typing.Optional[GeneratorConfigPayloadMode] = OMIT,
        phase_noise_rms_deg: typing.Optional[float] = OMIT,
        phase_offset_deg: typing.Optional[float] = OMIT,
        pilot_boost_db: typing.Optional[float] = OMIT,
        pilot_indices: typing.Optional[typing.Sequence[int]] = OMIT,
        pilot_mode: typing.Optional[GeneratorConfigPilotMode] = OMIT,
        pilot_spacing: typing.Optional[int] = OMIT,
        preset_id: typing.Optional[str] = OMIT,
        psk_order: typing.Optional[int] = OMIT,
        rms: typing.Optional[float] = OMIT,
        rrc_rolloff: typing.Optional[float] = OMIT,
        rrc_span_symbols: typing.Optional[int] = OMIT,
        sample_rate_hz: typing.Optional[float] = OMIT,
        samples_per_symbol: typing.Optional[int] = OMIT,
        seed: typing.Optional[int] = OMIT,
        shared_channel_settings: typing.Optional[bool] = OMIT,
        snr_db: typing.Optional[float] = OMIT,
        tone_count: typing.Optional[int] = OMIT,
        tone_frequency_hz: typing.Optional[float] = OMIT,
        version: typing.Optional[GeneratorConfigVersion] = OMIT,
        waveform: typing.Optional[GeneratorConfigWaveform] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GeneratedSignal]:
        """
        Parameters
        ----------
        bandwidth_hz : typing.Optional[float]

        burst_off_samples : typing.Optional[int]

        burst_on_samples : typing.Optional[int]

        burst_ramp_samples : typing.Optional[int]

        carrier_frequency_hz : typing.Optional[float]

        channel_gap_bins : typing.Optional[int]

        channel_modulations : typing.Optional[typing.Sequence[int]]

        channel_power_db : typing.Optional[typing.Sequence[float]]

        channel_subcarriers : typing.Optional[typing.Sequence[int]]

        clip_db : typing.Optional[float]

        cp_mode : typing.Optional[GeneratorConfigCpMode]

        cp_samples : typing.Optional[int]

        dc_i : typing.Optional[float]

        dc_null : typing.Optional[bool]

        dc_q : typing.Optional[float]

        dft_spreading : typing.Optional[bool]

        duration_ms : typing.Optional[float]

        fft_size : typing.Optional[int]

        filter_enabled : typing.Optional[bool]

        frequency_offset_hz : typing.Optional[float]

        fsk_deviation_hz : typing.Optional[float]

        gaussian_bt : typing.Optional[float]

        iq_gain_db : typing.Optional[float]

        iq_phase_deg : typing.Optional[float]

        length_mode : typing.Optional[GeneratorConfigLengthMode]

        modulation_order : typing.Optional[int]

        multitone_phase : typing.Optional[GeneratorConfigMultitonePhase]

        n_samples : typing.Optional[int]

        oversampling : typing.Optional[int]

        payload_bits : typing.Optional[str]

        payload_mode : typing.Optional[GeneratorConfigPayloadMode]

        phase_noise_rms_deg : typing.Optional[float]

        phase_offset_deg : typing.Optional[float]

        pilot_boost_db : typing.Optional[float]

        pilot_indices : typing.Optional[typing.Sequence[int]]

        pilot_mode : typing.Optional[GeneratorConfigPilotMode]

        pilot_spacing : typing.Optional[int]

        preset_id : typing.Optional[str]

        psk_order : typing.Optional[int]

        rms : typing.Optional[float]

        rrc_rolloff : typing.Optional[float]

        rrc_span_symbols : typing.Optional[int]

        sample_rate_hz : typing.Optional[float]

        samples_per_symbol : typing.Optional[int]

        seed : typing.Optional[int]

        shared_channel_settings : typing.Optional[bool]

        snr_db : typing.Optional[float]

        tone_count : typing.Optional[int]

        tone_frequency_hz : typing.Optional[float]

        version : typing.Optional[GeneratorConfigVersion]

        waveform : typing.Optional[GeneratorConfigWaveform]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GeneratedSignal]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/signal-generator/signals",
            method="POST",
            json={
                "bandwidth_hz": bandwidth_hz,
                "burst_off_samples": burst_off_samples,
                "burst_on_samples": burst_on_samples,
                "burst_ramp_samples": burst_ramp_samples,
                "carrier_frequency_hz": carrier_frequency_hz,
                "channel_gap_bins": channel_gap_bins,
                "channel_modulations": channel_modulations,
                "channel_power_db": channel_power_db,
                "channel_subcarriers": channel_subcarriers,
                "clip_db": clip_db,
                "cp_mode": cp_mode,
                "cp_samples": cp_samples,
                "dc_i": dc_i,
                "dc_null": dc_null,
                "dc_q": dc_q,
                "dft_spreading": dft_spreading,
                "duration_ms": duration_ms,
                "fft_size": fft_size,
                "filter_enabled": filter_enabled,
                "frequency_offset_hz": frequency_offset_hz,
                "fsk_deviation_hz": fsk_deviation_hz,
                "gaussian_bt": gaussian_bt,
                "iq_gain_db": iq_gain_db,
                "iq_phase_deg": iq_phase_deg,
                "length_mode": length_mode,
                "modulation_order": modulation_order,
                "multitone_phase": multitone_phase,
                "n_samples": n_samples,
                "oversampling": oversampling,
                "payload_bits": payload_bits,
                "payload_mode": payload_mode,
                "phase_noise_rms_deg": phase_noise_rms_deg,
                "phase_offset_deg": phase_offset_deg,
                "pilot_boost_db": pilot_boost_db,
                "pilot_indices": pilot_indices,
                "pilot_mode": pilot_mode,
                "pilot_spacing": pilot_spacing,
                "preset_id": preset_id,
                "psk_order": psk_order,
                "rms": rms,
                "rrc_rolloff": rrc_rolloff,
                "rrc_span_symbols": rrc_span_symbols,
                "sample_rate_hz": sample_rate_hz,
                "samples_per_symbol": samples_per_symbol,
                "seed": seed,
                "shared_channel_settings": shared_channel_settings,
                "snr_db": snr_db,
                "tone_count": tone_count,
                "tone_frequency_hz": tone_frequency_hz,
                "version": version,
                "waveform": waveform,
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
                    GeneratedSignal,
                    parse_obj_as(
                        type_=GeneratedSignal,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def get(
        self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GeneratedSignal]:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GeneratedSignal]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/signals/{encode_path_param(signal_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GeneratedSignal,
                    parse_obj_as(
                        type_=GeneratedSignal,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def archive(
        self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/signals/{encode_path_param(signal_id)}/archive",
            method="POST",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def dataset(
        self,
        signal_id: str,
        *,
        dataset_id: str,
        am_pm: typing.Optional[float] = OMIT,
        compression: typing.Optional[float] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        guard_samples: typing.Optional[int] = OMIT,
        memory: typing.Optional[float] = OMIT,
        noise_db: typing.Optional[float] = OMIT,
        pa_gain: typing.Optional[float] = OMIT,
        train_ratio: typing.Optional[float] = OMIT,
        val_ratio: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GeneratorDatasetResponse]:
        """
        Parameters
        ----------
        signal_id : str

        dataset_id : str

        am_pm : typing.Optional[float]

        compression : typing.Optional[float]

        display_name : typing.Optional[str]

        guard_samples : typing.Optional[int]

        memory : typing.Optional[float]

        noise_db : typing.Optional[float]

        pa_gain : typing.Optional[float]

        train_ratio : typing.Optional[float]

        val_ratio : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GeneratorDatasetResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/signals/{encode_path_param(signal_id)}/dataset",
            method="POST",
            json={
                "am_pm": am_pm,
                "compression": compression,
                "dataset_id": dataset_id,
                "display_name": display_name,
                "guard_samples": guard_samples,
                "memory": memory,
                "noise_db": noise_db,
                "pa_gain": pa_gain,
                "train_ratio": train_ratio,
                "val_ratio": val_ratio,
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
                    GeneratorDatasetResponse,
                    parse_obj_as(
                        type_=GeneratorDatasetResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def download(
        self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/signals/{encode_path_param(signal_id)}/download",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def input_csv(
        self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/signals/{encode_path_param(signal_id)}/input.csv",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def metadata(
        self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/signals/{encode_path_param(signal_id)}/metadata.json",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def restore(
        self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PaInputDataset]:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaInputDataset]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/signal-generator/signals/{encode_path_param(signal_id)}/restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaInputDataset,
                    parse_obj_as(
                        type_=PaInputDataset,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def validate(
        self,
        *,
        bandwidth_hz: typing.Optional[float] = OMIT,
        burst_off_samples: typing.Optional[int] = OMIT,
        burst_on_samples: typing.Optional[int] = OMIT,
        burst_ramp_samples: typing.Optional[int] = OMIT,
        carrier_frequency_hz: typing.Optional[float] = OMIT,
        channel_gap_bins: typing.Optional[int] = OMIT,
        channel_modulations: typing.Optional[typing.Sequence[int]] = OMIT,
        channel_power_db: typing.Optional[typing.Sequence[float]] = OMIT,
        channel_subcarriers: typing.Optional[typing.Sequence[int]] = OMIT,
        clip_db: typing.Optional[float] = OMIT,
        cp_mode: typing.Optional[GeneratorConfigCpMode] = OMIT,
        cp_samples: typing.Optional[int] = OMIT,
        dc_i: typing.Optional[float] = OMIT,
        dc_null: typing.Optional[bool] = OMIT,
        dc_q: typing.Optional[float] = OMIT,
        dft_spreading: typing.Optional[bool] = OMIT,
        duration_ms: typing.Optional[float] = OMIT,
        fft_size: typing.Optional[int] = OMIT,
        filter_enabled: typing.Optional[bool] = OMIT,
        frequency_offset_hz: typing.Optional[float] = OMIT,
        fsk_deviation_hz: typing.Optional[float] = OMIT,
        gaussian_bt: typing.Optional[float] = OMIT,
        iq_gain_db: typing.Optional[float] = OMIT,
        iq_phase_deg: typing.Optional[float] = OMIT,
        length_mode: typing.Optional[GeneratorConfigLengthMode] = OMIT,
        modulation_order: typing.Optional[int] = OMIT,
        multitone_phase: typing.Optional[GeneratorConfigMultitonePhase] = OMIT,
        n_samples: typing.Optional[int] = OMIT,
        oversampling: typing.Optional[int] = OMIT,
        payload_bits: typing.Optional[str] = OMIT,
        payload_mode: typing.Optional[GeneratorConfigPayloadMode] = OMIT,
        phase_noise_rms_deg: typing.Optional[float] = OMIT,
        phase_offset_deg: typing.Optional[float] = OMIT,
        pilot_boost_db: typing.Optional[float] = OMIT,
        pilot_indices: typing.Optional[typing.Sequence[int]] = OMIT,
        pilot_mode: typing.Optional[GeneratorConfigPilotMode] = OMIT,
        pilot_spacing: typing.Optional[int] = OMIT,
        preset_id: typing.Optional[str] = OMIT,
        psk_order: typing.Optional[int] = OMIT,
        rms: typing.Optional[float] = OMIT,
        rrc_rolloff: typing.Optional[float] = OMIT,
        rrc_span_symbols: typing.Optional[int] = OMIT,
        sample_rate_hz: typing.Optional[float] = OMIT,
        samples_per_symbol: typing.Optional[int] = OMIT,
        seed: typing.Optional[int] = OMIT,
        shared_channel_settings: typing.Optional[bool] = OMIT,
        snr_db: typing.Optional[float] = OMIT,
        tone_count: typing.Optional[int] = OMIT,
        tone_frequency_hz: typing.Optional[float] = OMIT,
        version: typing.Optional[GeneratorConfigVersion] = OMIT,
        waveform: typing.Optional[GeneratorConfigWaveform] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GeneratorConfig]:
        """
        Parameters
        ----------
        bandwidth_hz : typing.Optional[float]

        burst_off_samples : typing.Optional[int]

        burst_on_samples : typing.Optional[int]

        burst_ramp_samples : typing.Optional[int]

        carrier_frequency_hz : typing.Optional[float]

        channel_gap_bins : typing.Optional[int]

        channel_modulations : typing.Optional[typing.Sequence[int]]

        channel_power_db : typing.Optional[typing.Sequence[float]]

        channel_subcarriers : typing.Optional[typing.Sequence[int]]

        clip_db : typing.Optional[float]

        cp_mode : typing.Optional[GeneratorConfigCpMode]

        cp_samples : typing.Optional[int]

        dc_i : typing.Optional[float]

        dc_null : typing.Optional[bool]

        dc_q : typing.Optional[float]

        dft_spreading : typing.Optional[bool]

        duration_ms : typing.Optional[float]

        fft_size : typing.Optional[int]

        filter_enabled : typing.Optional[bool]

        frequency_offset_hz : typing.Optional[float]

        fsk_deviation_hz : typing.Optional[float]

        gaussian_bt : typing.Optional[float]

        iq_gain_db : typing.Optional[float]

        iq_phase_deg : typing.Optional[float]

        length_mode : typing.Optional[GeneratorConfigLengthMode]

        modulation_order : typing.Optional[int]

        multitone_phase : typing.Optional[GeneratorConfigMultitonePhase]

        n_samples : typing.Optional[int]

        oversampling : typing.Optional[int]

        payload_bits : typing.Optional[str]

        payload_mode : typing.Optional[GeneratorConfigPayloadMode]

        phase_noise_rms_deg : typing.Optional[float]

        phase_offset_deg : typing.Optional[float]

        pilot_boost_db : typing.Optional[float]

        pilot_indices : typing.Optional[typing.Sequence[int]]

        pilot_mode : typing.Optional[GeneratorConfigPilotMode]

        pilot_spacing : typing.Optional[int]

        preset_id : typing.Optional[str]

        psk_order : typing.Optional[int]

        rms : typing.Optional[float]

        rrc_rolloff : typing.Optional[float]

        rrc_span_symbols : typing.Optional[int]

        sample_rate_hz : typing.Optional[float]

        samples_per_symbol : typing.Optional[int]

        seed : typing.Optional[int]

        shared_channel_settings : typing.Optional[bool]

        snr_db : typing.Optional[float]

        tone_count : typing.Optional[int]

        tone_frequency_hz : typing.Optional[float]

        version : typing.Optional[GeneratorConfigVersion]

        waveform : typing.Optional[GeneratorConfigWaveform]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GeneratorConfig]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/signal-generator/validate",
            method="POST",
            json={
                "bandwidth_hz": bandwidth_hz,
                "burst_off_samples": burst_off_samples,
                "burst_on_samples": burst_on_samples,
                "burst_ramp_samples": burst_ramp_samples,
                "carrier_frequency_hz": carrier_frequency_hz,
                "channel_gap_bins": channel_gap_bins,
                "channel_modulations": channel_modulations,
                "channel_power_db": channel_power_db,
                "channel_subcarriers": channel_subcarriers,
                "clip_db": clip_db,
                "cp_mode": cp_mode,
                "cp_samples": cp_samples,
                "dc_i": dc_i,
                "dc_null": dc_null,
                "dc_q": dc_q,
                "dft_spreading": dft_spreading,
                "duration_ms": duration_ms,
                "fft_size": fft_size,
                "filter_enabled": filter_enabled,
                "frequency_offset_hz": frequency_offset_hz,
                "fsk_deviation_hz": fsk_deviation_hz,
                "gaussian_bt": gaussian_bt,
                "iq_gain_db": iq_gain_db,
                "iq_phase_deg": iq_phase_deg,
                "length_mode": length_mode,
                "modulation_order": modulation_order,
                "multitone_phase": multitone_phase,
                "n_samples": n_samples,
                "oversampling": oversampling,
                "payload_bits": payload_bits,
                "payload_mode": payload_mode,
                "phase_noise_rms_deg": phase_noise_rms_deg,
                "phase_offset_deg": phase_offset_deg,
                "pilot_boost_db": pilot_boost_db,
                "pilot_indices": pilot_indices,
                "pilot_mode": pilot_mode,
                "pilot_spacing": pilot_spacing,
                "preset_id": preset_id,
                "psk_order": psk_order,
                "rms": rms,
                "rrc_rolloff": rrc_rolloff,
                "rrc_span_symbols": rrc_span_symbols,
                "sample_rate_hz": sample_rate_hz,
                "samples_per_symbol": samples_per_symbol,
                "seed": seed,
                "shared_channel_settings": shared_channel_settings,
                "snr_db": snr_db,
                "tone_count": tone_count,
                "tone_frequency_hz": tone_frequency_hz,
                "version": version,
                "waveform": waveform,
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
                    GeneratorConfig,
                    parse_obj_as(
                        type_=GeneratorConfig,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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
