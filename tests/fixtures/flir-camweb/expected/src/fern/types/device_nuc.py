

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DeviceNuc(UniversalBaseModel):
    triggered: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Set this to true to trigger NUC
    """

    active: typing.Optional[bool] = None
    interval: typing.Optional[int] = pydantic.Field(default=None)
    """
    Time between NUC in seconds
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
