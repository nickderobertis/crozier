

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AwssqsConfig(UniversalBaseModel):
    endpoint: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Custom AWS endpoint URL (e.g., for LocalStack or specific regions).
    """

    queue_url: str = pydantic.Field()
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
