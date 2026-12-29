

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PstSpwConfiguration(UniversalBaseModel):
    """
    PstSPWConfiguration defines the configuration for a Mid Correlator
    Processing Region producing pulsar timing data.

    :param swp_id: SPW configuration ID [1..27]
    :param logical_fsp_ids: Logical FSP IDs
    :param receptors: list of receptors
    :param centre_frequency: Centre Frequency
    :param number_of_channels: Number of Channels
    """

    spw_id: int
    logical_fsp_ids: typing.List[int]
    receptors: typing.Optional[typing.List[str]] = None
    centre_frequency: float
    number_of_channels: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
