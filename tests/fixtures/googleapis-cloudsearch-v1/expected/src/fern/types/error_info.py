

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .error_message import ErrorMessage


class ErrorInfo(UniversalBaseModel):
    """
    Error information about the response.
    """

    error_messages: typing_extensions.Annotated[
        typing.Optional[typing.List[ErrorMessage]],
        FieldMetadata(alias="errorMessages"),
        pydantic.Field(alias="errorMessages"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
