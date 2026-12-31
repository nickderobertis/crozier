

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .current_user_full_name_validation_error_errors_item import CurrentUserFullNameValidationErrorErrorsItem


class CurrentUserFullNameValidationError(UniversalBaseModel):
    message: str
    errors: typing.List[CurrentUserFullNameValidationErrorErrorsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
