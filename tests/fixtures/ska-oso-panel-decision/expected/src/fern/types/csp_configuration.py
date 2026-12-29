

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .common_configuration import CommonConfiguration
from .low_cbf_configuration import LowCbfConfiguration
from .mid_cbf_configuration import MidCbfConfiguration
from .pss_configuration import PssConfiguration
from .pst_configuration import PstConfiguration
from .subarray_configuration import SubarrayConfiguration


class CspConfiguration(UniversalBaseModel):
    """
    Class to hold all CSP configuration.

    :param config_id: an ID for CSP configuration
    :param name: a user-friendly name to identify the CSP configuration
    :param subarray_config: Sub-array configuration to set
    :param common_config: the common CSP elements to set
    :param midcbf_config: the MidCBF configurations to set
    :param lowcbf_config: the LowCBF configurations to set
    :param pst_config: the PST configurations to set
    :param pss_config: the PSS configurations to set
    """

    config_id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    subarray: typing.Optional[SubarrayConfiguration] = None
    common: typing.Optional[CommonConfiguration] = None
    midcbf: typing.Optional[MidCbfConfiguration] = None
    lowcbf: typing.Optional[LowCbfConfiguration] = None
    pst: typing.Optional[PstConfiguration] = None
    pss: typing.Optional[PssConfiguration] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
