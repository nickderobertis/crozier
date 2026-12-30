

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .release_channel import ReleaseChannel


class AdminConfigNewVersionCheckDto(UniversalBaseModel):
    channel: ReleaseChannel
    enabled: bool = pydantic.Field()
    """
    Enabled
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
