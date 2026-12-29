

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .four_hundred_details_item_invalid_string_length_description import (
    FourHundredDetailsItemInvalidStringLengthDescription,
)


class FourHundredDetailsItemInvalidStringLength(UniversalBaseModel):
    description: typing.Optional[FourHundredDetailsItemInvalidStringLengthDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
