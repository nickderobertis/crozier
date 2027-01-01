

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Capturesrefund400Details_MissingRequiredParameter(UniversalBaseModel):
    issue: typing.Literal["MISSING_REQUIRED_PARAMETER"] = "MISSING_REQUIRED_PARAMETER"
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund400Details_InvalidParameterSyntax(UniversalBaseModel):
    issue: typing.Literal["INVALID_PARAMETER_SYNTAX"] = "INVALID_PARAMETER_SYNTAX"
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund400Details_InvalidStringLength(UniversalBaseModel):
    issue: typing.Literal["INVALID_STRING_LENGTH"] = "INVALID_STRING_LENGTH"
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Capturesrefund400Details = typing_extensions.Annotated[
    typing.Union[
        Capturesrefund400Details_MissingRequiredParameter,
        Capturesrefund400Details_InvalidParameterSyntax,
        Capturesrefund400Details_InvalidStringLength,
    ],
    pydantic.Field(discriminator="issue"),
]
