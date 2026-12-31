

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .validation_error_source import ValidationErrorSource


class ValidationError(UniversalBaseModel):
    """
    Field value is not valid
    """

    status: typing.Optional[str] = None
    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error title
    """

    detail: typing.Optional[str] = pydantic.Field(default=None)
    """
    Detailed description of the error
    """

    source: typing.Optional[ValidationErrorSource] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
