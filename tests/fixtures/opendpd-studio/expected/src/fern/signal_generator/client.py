

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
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
from ..types.pa_input_dataset import PaInputDataset
from ..types.signal_dataset import SignalDataset
from .raw_client import AsyncRawSignalGeneratorClient, RawSignalGeneratorClient


OMIT = typing.cast(typing.Any, ...)


class SignalGeneratorClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSignalGeneratorClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSignalGeneratorClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSignalGeneratorClient
        """
        return self._raw_client

    def dataset_download(
        self,
        dataset_id: str,
        *,
        version: typing.Optional[str] = None,
        collection: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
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
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_generator.dataset_download(
            dataset_id="dataset_id",
        )
        """
        _response = self._raw_client.dataset_download(
            dataset_id, version=version, collection=collection, request_options=request_options
        )
        return _response.data

    def counts(
        self,
        dataset_id: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetSampleCounts:
        """
        Parameters
        ----------
        dataset_id : str

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetSampleCounts
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_generator.counts(
            dataset_id="dataset_id",
        )
        """
        _response = self._raw_client.counts(dataset_id, version=version, request_options=request_options)
        return _response.data

    def generate_batch(
        self,
        *,
        configs: typing.Sequence[GeneratorConfig],
        dataset_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PaInputDataset]:
        """
        Parameters
        ----------
        configs : typing.Sequence[GeneratorConfig]

        dataset_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PaInputDataset]
            Successful Response

        Examples
        --------
        from fern import FernApi, GeneratorConfig

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_generator.generate_batch(
            configs=[GeneratorConfig()],
        )
        """
        _response = self._raw_client.generate_batch(
            configs=configs, dataset_name=dataset_name, request_options=request_options
        )
        return _response.data

    def signal_dataset(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SignalDataset:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalDataset
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_generator.signal_dataset(
            dataset_id="dataset_id",
        )
        """
        _response = self._raw_client.signal_dataset(dataset_id, request_options=request_options)
        return _response.data

    def archive_signal_dataset(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SignalDataset:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalDataset
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_generator.archive_signal_dataset(
            dataset_id="dataset_id",
        )
        """
        _response = self._raw_client.archive_signal_dataset(dataset_id, request_options=request_options)
        return _response.data

    def signal_dataset_download(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_generator.signal_dataset_download(
            dataset_id="dataset_id",
        )
        """
        _response = self._raw_client.signal_dataset_download(dataset_id, request_options=request_options)
        return _response.data

    def restore_signal_dataset(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SignalDataset:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalDataset
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_generator.restore_signal_dataset(
            dataset_id="dataset_id",
        )
        """
        _response = self._raw_client.restore_signal_dataset(dataset_id, request_options=request_options)
        return _response.data

    def list_presets(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[GeneratorPreset]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GeneratorPreset]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_generator.list_presets()
        """
        _response = self._raw_client.list_presets(request_options=request_options)
        return _response.data

    def inputs(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[PaInputDataset]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PaInputDataset]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_generator.inputs()
        """
        _response = self._raw_client.inputs(request_options=request_options)
        return _response.data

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
    ) -> GeneratedSignal:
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
        GeneratedSignal
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_generator.generate()
        """
        _response = self._raw_client.generate(
            bandwidth_hz=bandwidth_hz,
            burst_off_samples=burst_off_samples,
            burst_on_samples=burst_on_samples,
            burst_ramp_samples=burst_ramp_samples,
            carrier_frequency_hz=carrier_frequency_hz,
            channel_gap_bins=channel_gap_bins,
            channel_modulations=channel_modulations,
            channel_power_db=channel_power_db,
            channel_subcarriers=channel_subcarriers,
            clip_db=clip_db,
            cp_mode=cp_mode,
            cp_samples=cp_samples,
            dc_i=dc_i,
            dc_null=dc_null,
            dc_q=dc_q,
            dft_spreading=dft_spreading,
            duration_ms=duration_ms,
            fft_size=fft_size,
            filter_enabled=filter_enabled,
            frequency_offset_hz=frequency_offset_hz,
            fsk_deviation_hz=fsk_deviation_hz,
            gaussian_bt=gaussian_bt,
            iq_gain_db=iq_gain_db,
            iq_phase_deg=iq_phase_deg,
            length_mode=length_mode,
            modulation_order=modulation_order,
            multitone_phase=multitone_phase,
            n_samples=n_samples,
            oversampling=oversampling,
            payload_bits=payload_bits,
            payload_mode=payload_mode,
            phase_noise_rms_deg=phase_noise_rms_deg,
            phase_offset_deg=phase_offset_deg,
            pilot_boost_db=pilot_boost_db,
            pilot_indices=pilot_indices,
            pilot_mode=pilot_mode,
            pilot_spacing=pilot_spacing,
            preset_id=preset_id,
            psk_order=psk_order,
            rms=rms,
            rrc_rolloff=rrc_rolloff,
            rrc_span_symbols=rrc_span_symbols,
            sample_rate_hz=sample_rate_hz,
            samples_per_symbol=samples_per_symbol,
            seed=seed,
            shared_channel_settings=shared_channel_settings,
            snr_db=snr_db,
            tone_count=tone_count,
            tone_frequency_hz=tone_frequency_hz,
            version=version,
            waveform=waveform,
            request_options=request_options,
        )
        return _response.data

    def get(self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> GeneratedSignal:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneratedSignal
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_generator.get(
            signal_id="signal_id",
        )
        """
        _response = self._raw_client.get(signal_id, request_options=request_options)
        return _response.data

    def archive(self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_generator.archive(
            signal_id="signal_id",
        )
        """
        _response = self._raw_client.archive(signal_id, request_options=request_options)
        return _response.data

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
    ) -> GeneratorDatasetResponse:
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
        GeneratorDatasetResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_generator.dataset(
            signal_id="signal_id",
            dataset_id="dataset_id",
        )
        """
        _response = self._raw_client.dataset(
            signal_id,
            dataset_id=dataset_id,
            am_pm=am_pm,
            compression=compression,
            display_name=display_name,
            guard_samples=guard_samples,
            memory=memory,
            noise_db=noise_db,
            pa_gain=pa_gain,
            train_ratio=train_ratio,
            val_ratio=val_ratio,
            request_options=request_options,
        )
        return _response.data

    def download(self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_generator.download(
            signal_id="signal_id",
        )
        """
        _response = self._raw_client.download(signal_id, request_options=request_options)
        return _response.data

    def input_csv(self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_generator.input_csv(
            signal_id="signal_id",
        )
        """
        _response = self._raw_client.input_csv(signal_id, request_options=request_options)
        return _response.data

    def metadata(self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_generator.metadata(
            signal_id="signal_id",
        )
        """
        _response = self._raw_client.metadata(signal_id, request_options=request_options)
        return _response.data

    def restore(self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> PaInputDataset:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaInputDataset
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_generator.restore(
            signal_id="signal_id",
        )
        """
        _response = self._raw_client.restore(signal_id, request_options=request_options)
        return _response.data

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
    ) -> GeneratorConfig:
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
        GeneratorConfig
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.signal_generator.validate()
        """
        _response = self._raw_client.validate(
            bandwidth_hz=bandwidth_hz,
            burst_off_samples=burst_off_samples,
            burst_on_samples=burst_on_samples,
            burst_ramp_samples=burst_ramp_samples,
            carrier_frequency_hz=carrier_frequency_hz,
            channel_gap_bins=channel_gap_bins,
            channel_modulations=channel_modulations,
            channel_power_db=channel_power_db,
            channel_subcarriers=channel_subcarriers,
            clip_db=clip_db,
            cp_mode=cp_mode,
            cp_samples=cp_samples,
            dc_i=dc_i,
            dc_null=dc_null,
            dc_q=dc_q,
            dft_spreading=dft_spreading,
            duration_ms=duration_ms,
            fft_size=fft_size,
            filter_enabled=filter_enabled,
            frequency_offset_hz=frequency_offset_hz,
            fsk_deviation_hz=fsk_deviation_hz,
            gaussian_bt=gaussian_bt,
            iq_gain_db=iq_gain_db,
            iq_phase_deg=iq_phase_deg,
            length_mode=length_mode,
            modulation_order=modulation_order,
            multitone_phase=multitone_phase,
            n_samples=n_samples,
            oversampling=oversampling,
            payload_bits=payload_bits,
            payload_mode=payload_mode,
            phase_noise_rms_deg=phase_noise_rms_deg,
            phase_offset_deg=phase_offset_deg,
            pilot_boost_db=pilot_boost_db,
            pilot_indices=pilot_indices,
            pilot_mode=pilot_mode,
            pilot_spacing=pilot_spacing,
            preset_id=preset_id,
            psk_order=psk_order,
            rms=rms,
            rrc_rolloff=rrc_rolloff,
            rrc_span_symbols=rrc_span_symbols,
            sample_rate_hz=sample_rate_hz,
            samples_per_symbol=samples_per_symbol,
            seed=seed,
            shared_channel_settings=shared_channel_settings,
            snr_db=snr_db,
            tone_count=tone_count,
            tone_frequency_hz=tone_frequency_hz,
            version=version,
            waveform=waveform,
            request_options=request_options,
        )
        return _response.data


class AsyncSignalGeneratorClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSignalGeneratorClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSignalGeneratorClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSignalGeneratorClient
        """
        return self._raw_client

    async def dataset_download(
        self,
        dataset_id: str,
        *,
        version: typing.Optional[str] = None,
        collection: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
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
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_generator.dataset_download(
                dataset_id="dataset_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dataset_download(
            dataset_id, version=version, collection=collection, request_options=request_options
        )
        return _response.data

    async def counts(
        self,
        dataset_id: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetSampleCounts:
        """
        Parameters
        ----------
        dataset_id : str

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetSampleCounts
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_generator.counts(
                dataset_id="dataset_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.counts(dataset_id, version=version, request_options=request_options)
        return _response.data

    async def generate_batch(
        self,
        *,
        configs: typing.Sequence[GeneratorConfig],
        dataset_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PaInputDataset]:
        """
        Parameters
        ----------
        configs : typing.Sequence[GeneratorConfig]

        dataset_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PaInputDataset]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GeneratorConfig

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_generator.generate_batch(
                configs=[GeneratorConfig()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_batch(
            configs=configs, dataset_name=dataset_name, request_options=request_options
        )
        return _response.data

    async def signal_dataset(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SignalDataset:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalDataset
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_generator.signal_dataset(
                dataset_id="dataset_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.signal_dataset(dataset_id, request_options=request_options)
        return _response.data

    async def archive_signal_dataset(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SignalDataset:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalDataset
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_generator.archive_signal_dataset(
                dataset_id="dataset_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.archive_signal_dataset(dataset_id, request_options=request_options)
        return _response.data

    async def signal_dataset_download(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_generator.signal_dataset_download(
                dataset_id="dataset_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.signal_dataset_download(dataset_id, request_options=request_options)
        return _response.data

    async def restore_signal_dataset(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SignalDataset:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignalDataset
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_generator.restore_signal_dataset(
                dataset_id="dataset_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_signal_dataset(dataset_id, request_options=request_options)
        return _response.data

    async def list_presets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GeneratorPreset]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GeneratorPreset]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_generator.list_presets()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_presets(request_options=request_options)
        return _response.data

    async def inputs(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[PaInputDataset]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PaInputDataset]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_generator.inputs()


        asyncio.run(main())
        """
        _response = await self._raw_client.inputs(request_options=request_options)
        return _response.data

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
    ) -> GeneratedSignal:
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
        GeneratedSignal
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_generator.generate()


        asyncio.run(main())
        """
        _response = await self._raw_client.generate(
            bandwidth_hz=bandwidth_hz,
            burst_off_samples=burst_off_samples,
            burst_on_samples=burst_on_samples,
            burst_ramp_samples=burst_ramp_samples,
            carrier_frequency_hz=carrier_frequency_hz,
            channel_gap_bins=channel_gap_bins,
            channel_modulations=channel_modulations,
            channel_power_db=channel_power_db,
            channel_subcarriers=channel_subcarriers,
            clip_db=clip_db,
            cp_mode=cp_mode,
            cp_samples=cp_samples,
            dc_i=dc_i,
            dc_null=dc_null,
            dc_q=dc_q,
            dft_spreading=dft_spreading,
            duration_ms=duration_ms,
            fft_size=fft_size,
            filter_enabled=filter_enabled,
            frequency_offset_hz=frequency_offset_hz,
            fsk_deviation_hz=fsk_deviation_hz,
            gaussian_bt=gaussian_bt,
            iq_gain_db=iq_gain_db,
            iq_phase_deg=iq_phase_deg,
            length_mode=length_mode,
            modulation_order=modulation_order,
            multitone_phase=multitone_phase,
            n_samples=n_samples,
            oversampling=oversampling,
            payload_bits=payload_bits,
            payload_mode=payload_mode,
            phase_noise_rms_deg=phase_noise_rms_deg,
            phase_offset_deg=phase_offset_deg,
            pilot_boost_db=pilot_boost_db,
            pilot_indices=pilot_indices,
            pilot_mode=pilot_mode,
            pilot_spacing=pilot_spacing,
            preset_id=preset_id,
            psk_order=psk_order,
            rms=rms,
            rrc_rolloff=rrc_rolloff,
            rrc_span_symbols=rrc_span_symbols,
            sample_rate_hz=sample_rate_hz,
            samples_per_symbol=samples_per_symbol,
            seed=seed,
            shared_channel_settings=shared_channel_settings,
            snr_db=snr_db,
            tone_count=tone_count,
            tone_frequency_hz=tone_frequency_hz,
            version=version,
            waveform=waveform,
            request_options=request_options,
        )
        return _response.data

    async def get(self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> GeneratedSignal:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneratedSignal
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_generator.get(
                signal_id="signal_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get(signal_id, request_options=request_options)
        return _response.data

    async def archive(self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_generator.archive(
                signal_id="signal_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.archive(signal_id, request_options=request_options)
        return _response.data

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
    ) -> GeneratorDatasetResponse:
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
        GeneratorDatasetResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_generator.dataset(
                signal_id="signal_id",
                dataset_id="dataset_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dataset(
            signal_id,
            dataset_id=dataset_id,
            am_pm=am_pm,
            compression=compression,
            display_name=display_name,
            guard_samples=guard_samples,
            memory=memory,
            noise_db=noise_db,
            pa_gain=pa_gain,
            train_ratio=train_ratio,
            val_ratio=val_ratio,
            request_options=request_options,
        )
        return _response.data

    async def download(self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_generator.download(
                signal_id="signal_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download(signal_id, request_options=request_options)
        return _response.data

    async def input_csv(self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_generator.input_csv(
                signal_id="signal_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.input_csv(signal_id, request_options=request_options)
        return _response.data

    async def metadata(self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_generator.metadata(
                signal_id="signal_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.metadata(signal_id, request_options=request_options)
        return _response.data

    async def restore(
        self, signal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PaInputDataset:
        """
        Parameters
        ----------
        signal_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaInputDataset
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_generator.restore(
                signal_id="signal_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore(signal_id, request_options=request_options)
        return _response.data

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
    ) -> GeneratorConfig:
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
        GeneratorConfig
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.signal_generator.validate()


        asyncio.run(main())
        """
        _response = await self._raw_client.validate(
            bandwidth_hz=bandwidth_hz,
            burst_off_samples=burst_off_samples,
            burst_on_samples=burst_on_samples,
            burst_ramp_samples=burst_ramp_samples,
            carrier_frequency_hz=carrier_frequency_hz,
            channel_gap_bins=channel_gap_bins,
            channel_modulations=channel_modulations,
            channel_power_db=channel_power_db,
            channel_subcarriers=channel_subcarriers,
            clip_db=clip_db,
            cp_mode=cp_mode,
            cp_samples=cp_samples,
            dc_i=dc_i,
            dc_null=dc_null,
            dc_q=dc_q,
            dft_spreading=dft_spreading,
            duration_ms=duration_ms,
            fft_size=fft_size,
            filter_enabled=filter_enabled,
            frequency_offset_hz=frequency_offset_hz,
            fsk_deviation_hz=fsk_deviation_hz,
            gaussian_bt=gaussian_bt,
            iq_gain_db=iq_gain_db,
            iq_phase_deg=iq_phase_deg,
            length_mode=length_mode,
            modulation_order=modulation_order,
            multitone_phase=multitone_phase,
            n_samples=n_samples,
            oversampling=oversampling,
            payload_bits=payload_bits,
            payload_mode=payload_mode,
            phase_noise_rms_deg=phase_noise_rms_deg,
            phase_offset_deg=phase_offset_deg,
            pilot_boost_db=pilot_boost_db,
            pilot_indices=pilot_indices,
            pilot_mode=pilot_mode,
            pilot_spacing=pilot_spacing,
            preset_id=preset_id,
            psk_order=psk_order,
            rms=rms,
            rrc_rolloff=rrc_rolloff,
            rrc_span_symbols=rrc_span_symbols,
            sample_rate_hz=sample_rate_hz,
            samples_per_symbol=samples_per_symbol,
            seed=seed,
            shared_channel_settings=shared_channel_settings,
            snr_db=snr_db,
            tone_count=tone_count,
            tone_frequency_hz=tone_frequency_hz,
            version=version,
            waveform=waveform,
            request_options=request_options,
        )
        return _response.data
