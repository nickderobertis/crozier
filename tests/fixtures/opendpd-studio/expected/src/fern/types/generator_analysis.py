

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GeneratorAnalysis(UniversalBaseModel):
    active_carriers: int
    allocation: typing.List[typing.Dict[str, typing.Any]]
    ccdf_db: typing.List[float]
    ccdf_probability: typing.List[float]
    complete_symbols: int
    constellation_i: typing.List[float]
    constellation_q: typing.List[float]
    cp_lengths_samples: typing.List[int]
    data_carriers: int
    dc_magnitude: float
    duration_ms: float
    evm_per_subcarrier_percent: typing.Optional[typing.List[float]] = None
    evm_per_symbol_percent: typing.Optional[typing.List[float]] = None
    evm_percent: typing.Optional[float] = None
    evm_subcarrier_indices: typing.Optional[typing.List[int]] = None
    evm_symbols: int
    frequency_mhz: typing.List[float]
    mean_power_dbfs: float
    notes: typing.List[str]
    occupied_bandwidth99hz: typing_extensions.Annotated[
        float, FieldMetadata(alias="occupied_bandwidth_99_hz"), pydantic.Field(alias="occupied_bandwidth_99_hz")
    ]
    papr_db: float
    peak: float
    pilot_carriers: int
    psd_dbfs_hz: typing.List[float]
    reference_i: typing.List[float]
    reference_q: typing.List[float]
    rms: float
    sample_count: int
    sample_rate_hz: float
    subcarrier_spacing_hz: typing.Optional[float] = None
    time_envelope: typing.List[float]
    time_i: typing.List[float]
    time_q: typing.List[float]
    time_us: typing.List[float]
    trailing_samples: int
    useful_symbol_us: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
