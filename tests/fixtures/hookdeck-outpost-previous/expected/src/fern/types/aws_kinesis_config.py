

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AwsKinesisConfig(UniversalBaseModel):
    stream_name: str = pydantic.Field()
    """
    The name of the AWS Kinesis stream.
    """

    region: str = pydantic.Field()
    """
    The AWS region where the Kinesis stream is located.
    """

    endpoint: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Custom AWS endpoint URL (e.g., for LocalStack or VPC endpoints).
    """

    partition_key_template: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. JMESPath template to extract the partition key from the event payload (e.g., `metadata."event-id"`). Defaults to event ID.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
