

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .invalidparametersyntax_description import InvalidparametersyntaxDescription
from .invalidparametervalue_description import InvalidparametervalueDescription
from .invalidstringlength_description import InvalidstringlengthDescription
from .invalidstringmaxlength_description import InvalidstringmaxlengthDescription
from .missingrequiredparameter_description import MissingrequiredparameterDescription


class FourHundredDetails_InvalidParameterValue(UniversalBaseModel):
    issue: typing.Literal["INVALID_PARAMETER_VALUE"] = "INVALID_PARAMETER_VALUE"
    description: typing.Optional[InvalidparametervalueDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class FourHundredDetails_MissingRequiredParameter(UniversalBaseModel):
    issue: typing.Literal["MISSING_REQUIRED_PARAMETER"] = "MISSING_REQUIRED_PARAMETER"
    description: typing.Optional[MissingrequiredparameterDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class FourHundredDetails_InvalidStringLength(UniversalBaseModel):
    issue: typing.Literal["INVALID_STRING_LENGTH"] = "INVALID_STRING_LENGTH"
    description: typing.Optional[InvalidstringlengthDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class FourHundredDetails_InvalidStringMaxLength(UniversalBaseModel):
    issue: typing.Literal["INVALID_STRING_MAX_LENGTH"] = "INVALID_STRING_MAX_LENGTH"
    description: typing.Optional[InvalidstringmaxlengthDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class FourHundredDetails_InvalidParameterSyntax(UniversalBaseModel):
    issue: typing.Literal["INVALID_PARAMETER_SYNTAX"] = "INVALID_PARAMETER_SYNTAX"
    description: typing.Optional[InvalidparametersyntaxDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


FourHundredDetails = typing_extensions.Annotated[
    typing.Union[
        FourHundredDetails_InvalidParameterValue,
        FourHundredDetails_MissingRequiredParameter,
        FourHundredDetails_InvalidStringLength,
        FourHundredDetails_InvalidStringMaxLength,
        FourHundredDetails_InvalidParameterSyntax,
    ],
    pydantic.Field(discriminator="issue"),
]
