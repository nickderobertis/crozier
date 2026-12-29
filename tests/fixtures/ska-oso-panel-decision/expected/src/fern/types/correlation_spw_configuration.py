

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .channel_averaging_factor import ChannelAveragingFactor


class CorrelationSpwConfiguration(UniversalBaseModel):
    """
    CorrelationSPWConfiguration defines the configuration for a CSP Frequency Slice
    Processor.

    :param swp_id: SWP configuration ID [1..27]
    :param logical_fsp_ids: Logical FPS Ids
    :param receptors: list of receptors
    :param zoom_factor: zoom factor [0..6]
    :param centre_frequency: Centre Frequency
    :param number_of_channels: Number of Channels
    :param channel_averaging_factor: Channel Average Factor
    :param time_integration_factor: integer multiple of correlation integration time (140ms) [1..10]
    """

    spw_id: int
    logical_fsp_ids: typing.List[int]
    receptors: typing.Optional[typing.List[str]] = None
    zoom_factor: int
    centre_frequency: float
    number_of_channels: int
    channel_averaging_factor: typing.Optional[ChannelAveragingFactor] = None
    time_integration_factor: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
