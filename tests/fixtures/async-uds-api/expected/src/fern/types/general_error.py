

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .error_code import ErrorCode


class GeneralError(UniversalBaseModel):
    """
    General error.
    """

    error_code: typing_extensions.Annotated[
        ErrorCode, FieldMetadata(alias="errorCode"), pydantic.Field(alias="errorCode")
    ]
    message: str = pydantic.Field()
    """
    Error description.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
