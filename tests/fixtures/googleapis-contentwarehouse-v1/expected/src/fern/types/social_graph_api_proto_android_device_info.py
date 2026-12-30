

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SocialGraphApiProtoAndroidDeviceInfo(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    This string will represent either the device make and model in the case of FSA2, or the device model in the case of FSA1.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
