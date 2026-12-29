

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sdp_script import SdpScript


class SdpConfiguration(UniversalBaseModel):
    """
    represents the optional SDP configuration for an observation described by an SBDefinition

    :param sdp_script: The SDP script to be run on the data
    :param script_version: the version of the script to be run on the data
    :param script_parameters: a free form dictionary that captures the parameters of the script
    """

    sdp_script: SdpScript
    script_version: typing.Optional[str] = None
    script_parameters: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
