

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Choices(UniversalBaseModel):
    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    label of the choice
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    value of the choice
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
