

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ConfigurationAddOnsItem(UniversalBaseModel):
    data: typing.Optional[float] = pydantic.Field(default=None)
    """
    Value
    """

    time: typing.Optional[float] = pydantic.Field(default=None)
    """
    Time in milli-seconds
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type of Addon
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
