

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .validation_codes import ValidationCodes
from .validation_data import ValidationData
from .validation_result import ValidationResult


class Validation(UniversalBaseModel):
    validation_code: typing_extensions.Annotated[
        ValidationCodes, FieldMetadata(alias="validationCode"), pydantic.Field(alias="validationCode")
    ]
    performed: bool = pydantic.Field()
    """
    Whether the validation has been performed or not
    """

    result: ValidationResult
    message: str = pydantic.Field()
    """
    Textual description of the validation result
    """

    message_template: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="messageTemplate"),
        pydantic.Field(
            alias="messageTemplate",
            description="Textual description of the validation result, using the JavaScript template literal format",
        ),
    ] = None
    """
    Textual description of the validation result, using the JavaScript template literal format
    """

    data: typing.Optional[ValidationData] = pydantic.Field(default=None)
    """
    validation-specific data. Could be used by the UI to show more detail to the user
    """

    details: typing.Optional[str] = pydantic.Field(default=None)
    """
    Command output or some other details about the validation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
