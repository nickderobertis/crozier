

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AlertErrorDetails(UniversalBaseModel):
    """
    Error details for the alert.
    """

    error_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errorCode"),
        pydantic.Field(alias="errorCode", description="Error code."),
    ] = None
    """
    Error code.
    """

    error_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errorMessage"),
        pydantic.Field(alias="errorMessage", description="Error Message."),
    ] = None
    """
    Error Message.
    """

    occurrences: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of occurrences.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
