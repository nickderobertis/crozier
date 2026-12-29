

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .four_hundred_details_item_invalid_array_length_description import (
    FourHundredDetailsItemInvalidArrayLengthDescription,
)
from .four_hundred_details_item_invalid_parameter_syntax_description import (
    FourHundredDetailsItemInvalidParameterSyntaxDescription,
)
from .four_hundred_details_item_invalid_parameter_value_description import (
    FourHundredDetailsItemInvalidParameterValueDescription,
)
from .four_hundred_details_item_invalid_string_length_description import (
    FourHundredDetailsItemInvalidStringLengthDescription,
)


class FourHundredDetailsItem_InvalidStringLength(UniversalBaseModel):
    issue: typing.Literal["INVALID_STRING_LENGTH"] = "INVALID_STRING_LENGTH"
    description: typing.Optional[FourHundredDetailsItemInvalidStringLengthDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class FourHundredDetailsItem_InvalidParameterSyntax(UniversalBaseModel):
    issue: typing.Literal["INVALID_PARAMETER_SYNTAX"] = "INVALID_PARAMETER_SYNTAX"
    description: typing.Optional[FourHundredDetailsItemInvalidParameterSyntaxDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class FourHundredDetailsItem_InvalidParameterValue(UniversalBaseModel):
    issue: typing.Literal["INVALID_PARAMETER_VALUE"] = "INVALID_PARAMETER_VALUE"
    description: typing.Optional[FourHundredDetailsItemInvalidParameterValueDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class FourHundredDetailsItem_InvalidArrayLength(UniversalBaseModel):
    issue: typing.Literal["INVALID_ARRAY_LENGTH"] = "INVALID_ARRAY_LENGTH"
    description: typing.Optional[FourHundredDetailsItemInvalidArrayLengthDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


FourHundredDetailsItem = typing_extensions.Annotated[
    typing.Union[
        FourHundredDetailsItem_InvalidStringLength,
        FourHundredDetailsItem_InvalidParameterSyntax,
        FourHundredDetailsItem_InvalidParameterValue,
        FourHundredDetailsItem_InvalidArrayLength,
    ],
    pydantic.Field(discriminator="issue"),
]
