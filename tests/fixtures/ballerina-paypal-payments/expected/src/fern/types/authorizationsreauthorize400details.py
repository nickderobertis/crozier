

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .invalidparametersyntax1description import Invalidparametersyntax1Description
from .invalidstringlength1description import Invalidstringlength1Description
from .invalidstringmaxlength1description import Invalidstringmaxlength1Description
from .missingrequiredparameter1description import Missingrequiredparameter1Description


class Authorizationsreauthorize400Details_MissingRequiredParameter(UniversalBaseModel):
    issue: typing.Literal["MISSING_REQUIRED_PARAMETER"] = "MISSING_REQUIRED_PARAMETER"
    description: typing.Optional[Missingrequiredparameter1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Authorizationsreauthorize400Details_InvalidStringLength(UniversalBaseModel):
    issue: typing.Literal["INVALID_STRING_LENGTH"] = "INVALID_STRING_LENGTH"
    description: typing.Optional[Invalidstringlength1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Authorizationsreauthorize400Details_InvalidStringMaxLength(UniversalBaseModel):
    issue: typing.Literal["INVALID_STRING_MAX_LENGTH"] = "INVALID_STRING_MAX_LENGTH"
    description: typing.Optional[Invalidstringmaxlength1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Authorizationsreauthorize400Details_InvalidParameterSyntax(UniversalBaseModel):
    issue: typing.Literal["INVALID_PARAMETER_SYNTAX"] = "INVALID_PARAMETER_SYNTAX"
    description: typing.Optional[Invalidparametersyntax1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Authorizationsreauthorize400Details = typing_extensions.Annotated[
    typing.Union[
        Authorizationsreauthorize400Details_MissingRequiredParameter,
        Authorizationsreauthorize400Details_InvalidStringLength,
        Authorizationsreauthorize400Details_InvalidStringMaxLength,
        Authorizationsreauthorize400Details_InvalidParameterSyntax,
    ],
    pydantic.Field(discriminator="issue"),
]
