

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .rate_limit_error_title import RateLimitErrorTitle


class RateLimitError(UniversalBaseModel):
    """
    Rate limit exceeded error response following Problem Details format
    > [!tip]
    > All endpoints may return this response
    """

    status: int
    title: RateLimitErrorTitle
    retry_after: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="retryAfter"),
        pydantic.Field(alias="retryAfter", description="Number of seconds to wait before making a new request"),
    ]
    """
    Number of seconds to wait before making a new request
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
