

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .validation_error_errors_item import ValidationErrorErrorsItem


class ValidationError(UniversalBaseModel):
    """
    Validation Error
    """

    message: str
    documentation_url: str
    errors: typing.Optional[typing.List[ValidationErrorErrorsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
