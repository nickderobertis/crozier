

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .receiver_band import ReceiverBand
from .ska_oso_pdm_sb_definition_csp_midcbf_band5b_subband import SkaOsoPdmSbDefinitionCspMidcbfBand5BSubband
from .subband import Subband


class MidCbfConfiguration(UniversalBaseModel):
    """
    Class to hold all Correlation SPW configurations.

    :param frequency_band: Frequency Band
    :param subbands: list of subbands configurations
    :param band5b_subband: the band5b subband to be used if the frequency band is Band 5b
    """

    frequency_band: ReceiverBand
    subbands: typing.Optional[typing.List[Subband]] = None
    band5b_subband: typing.Optional[SkaOsoPdmSbDefinitionCspMidcbfBand5BSubband] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
