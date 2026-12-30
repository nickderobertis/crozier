

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .validation_error_errors_item_value import ValidationErrorErrorsItemValue


class ValidationErrorErrorsItem(UniversalBaseModel):
    resource: typing.Optional[str] = None
    field: typing.Optional[str] = None
    message: typing.Optional[str] = None
    code: str
    index: typing.Optional[int] = None
    value: typing.Optional[ValidationErrorErrorsItemValue] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
