

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AwssqsConfigUpdate(UniversalBaseModel):
    """
    Partial AWS SQS config for PATCH updates (RFC 7396 merge-patch).
    """

    endpoint: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Custom AWS endpoint URL (e.g., for LocalStack or specific regions).
    """

    queue_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL of the SQS queue.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
