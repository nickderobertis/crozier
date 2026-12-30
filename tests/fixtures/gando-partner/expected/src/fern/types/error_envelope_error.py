

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .error_envelope_error_code import ErrorEnvelopeErrorCode


class ErrorEnvelopeError(UniversalBaseModel):
    code: ErrorEnvelopeErrorCode = pydantic.Field()
    """
    Machine-readable error code — exhaustive enum in OpenAPI (`PartnerErrorCode`).
    """

    message: str = pydantic.Field()
    """
    Human-readable error message.
    """

    request_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="requestId"),
        pydantic.Field(alias="requestId", description="Request correlation ID — include in support tickets."),
    ]
    """
    Request correlation ID — include in support tickets.
    """

    details: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Optional structured details.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
