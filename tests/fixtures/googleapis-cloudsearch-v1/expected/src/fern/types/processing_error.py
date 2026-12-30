

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .field_violation import FieldViolation
from .processing_error_code import ProcessingErrorCode


class ProcessingError(UniversalBaseModel):
    code: typing.Optional[ProcessingErrorCode] = pydantic.Field(default=None)
    """
    Error code indicating the nature of the error.
    """

    error_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errorMessage"),
        pydantic.Field(alias="errorMessage", description="The description of the error."),
    ] = None
    """
    The description of the error.
    """

    field_violations: typing_extensions.Annotated[
        typing.Optional[typing.List[FieldViolation]],
        FieldMetadata(alias="fieldViolations"),
        pydantic.Field(
            alias="fieldViolations",
            description="In case the item fields are invalid, this field contains the details about the validation errors.",
        ),
    ] = None
    """
    In case the item fields are invalid, this field contains the details about the validation errors.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
