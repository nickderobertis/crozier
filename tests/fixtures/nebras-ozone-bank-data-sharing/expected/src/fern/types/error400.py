

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .error400error_code import Error400ErrorCode
from .error_message import ErrorMessage


class Error400(UniversalBaseModel):
    """
    Default error response payload structure for Ozone Connect
    """

    error_code: typing_extensions.Annotated[
        Error400ErrorCode,
        FieldMetadata(alias="errorCode"),
        pydantic.Field(
            alias="errorCode",
            description="Error code identifying the problem that occurred. This may either be one of the prescribed Error Code(s) or a namespaced Error Code where the namespace is the system or organisation that has responded with the error, and the code is the code specific to the system or organisation. organisation or system.\nLFIs should implement error codes based on the prescribed codes or guidance in the standards, with non-specific codes maintained for backward compatibility with version 1.2.",
        ),
    ]
    """
    Error code identifying the problem that occurred. This may either be one of the prescribed Error Code(s) or a namespaced Error Code where the namespace is the system or organisation that has responded with the error, and the code is the code specific to the system or organisation. organisation or system.
    LFIs should implement error codes based on the prescribed codes or guidance in the standards, with non-specific codes maintained for backward compatibility with version 1.2.
    """

    error_message: typing_extensions.Annotated[
        ErrorMessage, FieldMetadata(alias="errorMessage"), pydantic.Field(alias="errorMessage")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
