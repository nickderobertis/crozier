

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .generator_config_cp_mode import GeneratorConfigCpMode
from .generator_config_length_mode import GeneratorConfigLengthMode
from .generator_config_multitone_phase import GeneratorConfigMultitonePhase
from .generator_config_payload_mode import GeneratorConfigPayloadMode
from .generator_config_pilot_mode import GeneratorConfigPilotMode
from .generator_config_version import GeneratorConfigVersion
from .generator_config_waveform import GeneratorConfigWaveform


class GeneratorConfig(UniversalBaseModel):
    bandwidth_hz: typing.Optional[float] = None
    burst_off_samples: typing.Optional[int] = None
    burst_on_samples: typing.Optional[int] = None
    burst_ramp_samples: typing.Optional[int] = None
    carrier_frequency_hz: typing.Optional[float] = None
    channel_gap_bins: typing.Optional[int] = None
    channel_modulations: typing.Optional[typing.List[int]] = None
    channel_power_db: typing.Optional[typing.List[float]] = None
    channel_subcarriers: typing.Optional[typing.List[int]] = None
    clip_db: typing.Optional[float] = None
    cp_mode: typing.Optional[GeneratorConfigCpMode] = None
    cp_samples: typing.Optional[int] = None
    dc_i: typing.Optional[float] = None
    dc_null: typing.Optional[bool] = None
    dc_q: typing.Optional[float] = None
    dft_spreading: typing.Optional[bool] = None
    duration_ms: typing.Optional[float] = None
    fft_size: typing.Optional[int] = None
    filter_enabled: typing.Optional[bool] = None
    frequency_offset_hz: typing.Optional[float] = None
    fsk_deviation_hz: typing.Optional[float] = None
    gaussian_bt: typing.Optional[float] = None
    iq_gain_db: typing.Optional[float] = None
    iq_phase_deg: typing.Optional[float] = None
    length_mode: typing.Optional[GeneratorConfigLengthMode] = None
    modulation_order: typing.Optional[int] = None
    multitone_phase: typing.Optional[GeneratorConfigMultitonePhase] = None
    n_samples: typing.Optional[int] = None
    oversampling: typing.Optional[int] = None
    payload_bits: typing.Optional[str] = None
    payload_mode: typing.Optional[GeneratorConfigPayloadMode] = None
    phase_noise_rms_deg: typing.Optional[float] = None
    phase_offset_deg: typing.Optional[float] = None
    pilot_boost_db: typing.Optional[float] = None
    pilot_indices: typing.Optional[typing.List[int]] = None
    pilot_mode: typing.Optional[GeneratorConfigPilotMode] = None
    pilot_spacing: typing.Optional[int] = None
    preset_id: typing.Optional[str] = None
    psk_order: typing.Optional[int] = None
    rms: typing.Optional[float] = None
    rrc_rolloff: typing.Optional[float] = None
    rrc_span_symbols: typing.Optional[int] = None
    sample_rate_hz: typing.Optional[float] = None
    samples_per_symbol: typing.Optional[int] = None
    seed: typing.Optional[int] = None
    shared_channel_settings: typing.Optional[bool] = None
    snr_db: typing.Optional[float] = None
    tone_count: typing.Optional[int] = None
    tone_frequency_hz: typing.Optional[float] = None
    version: typing.Optional[GeneratorConfigVersion] = None
    waveform: typing.Optional[GeneratorConfigWaveform] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
