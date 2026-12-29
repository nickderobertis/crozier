

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TextValues(UniversalBaseModel):
    """
    List of text values.
    """

    values: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The maximum allowable length for text values is 2048 characters.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
