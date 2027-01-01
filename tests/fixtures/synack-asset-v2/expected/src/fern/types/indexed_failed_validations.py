

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .failed_validation import FailedValidation


class IndexedFailedValidations(UniversalBaseModel):
    index: typing.Optional[int] = pydantic.Field(default=None)
    """
    Zero-based index indicating the which item in request containing an array of items has failed validation.
    """

    failed_validation: typing_extensions.Annotated[
        typing.Optional[typing.List[FailedValidation]],
        FieldMetadata(alias="failedValidation"),
        pydantic.Field(alias="failedValidation", description="Array of failed validation rules."),
    ] = None
    """
    Array of failed validation rules.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
