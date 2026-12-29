

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Text(UniversalBaseModel):
    text: str = pydantic.Field()
    """
    UTF-8 text, at most 8 MiB in bytes; JSON body at most 16 MiB. PATCH appends this text.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
