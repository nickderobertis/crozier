

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GlobalSetting(UniversalBaseModel):
    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    key of the setting
    """

    value: str = pydantic.Field()
    """
    value of the setting
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    description of the setting
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
