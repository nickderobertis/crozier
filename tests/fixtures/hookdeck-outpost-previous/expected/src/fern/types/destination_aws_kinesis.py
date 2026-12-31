

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .aws_kinesis_config import AwsKinesisConfig
from .aws_kinesis_credentials import AwsKinesisCredentials
from .filter import Filter
from .topics import Topics


class DestinationAwsKinesis(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Control plane generated ID or user provided ID for the destination.
    """

    topics: Topics
    filter: typing.Optional[Filter] = None
    disabled_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    ISO Date when the destination was disabled, or null if enabled.
    """

    created_at: dt.datetime = pydantic.Field()
    """
    ISO Date when the destination was created.
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    ISO Date when the destination was last updated.
    """

    config: AwsKinesisConfig
    credentials: AwsKinesisCredentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = pydantic.Field(default=None)
    """
    Static key-value pairs merged into event metadata on every attempt.
    """

    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = pydantic.Field(default=None)
    """
    Arbitrary contextual information stored with the destination.
    """

    target: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human-readable representation of the destination target (Kinesis stream name). Read-only.
    """

    target_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    A URL link to the destination target (AWS Console link to the stream). Read-only.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
