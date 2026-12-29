

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ska_oso_services_common_osdmapper_band5b_subband import SkaOsoServicesCommonOsdmapperBand5BSubband


class FrequencyBand(UniversalBaseModel):
    max_frequency_hz: float
    min_frequency_hz: float
    rx_id: typing.Optional[str] = None
    band5b_subbands: typing.Optional[typing.List[SkaOsoServicesCommonOsdmapperBand5BSubband]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
