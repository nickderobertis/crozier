

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .aws_kinesis_config import AwsKinesisConfig
from .aws_kinesis_credentials import AwsKinesisCredentials
from .awss3config import Awss3Config
from .awss3credentials import Awss3Credentials
from .awssqs_config import AwssqsConfig
from .awssqs_credentials import AwssqsCredentials
from .azure_service_bus_config import AzureServiceBusConfig
from .azure_service_bus_credentials import AzureServiceBusCredentials
from .filter import Filter
from .gcp_pub_sub_config import GcpPubSubConfig
from .gcp_pub_sub_credentials import GcpPubSubCredentials
from .hookdeck_credentials import HookdeckCredentials
from .kafka_config import KafkaConfig
from .kafka_credentials import KafkaCredentials
from .rabbit_mq_config import RabbitMqConfig
from .rabbit_mq_credentials import RabbitMqCredentials
from .topics import Topics
from .webhook_config import WebhookConfig
from .webhook_credentials import WebhookCredentials


class Destination_Webhook(UniversalBaseModel):
    type: typing.Literal["webhook"] = "webhook"
    id: str
    topics: Topics
    filter: typing.Optional[Filter] = None
    disabled_at: typing.Optional[dt.datetime] = None
    created_at: dt.datetime
    updated_at: dt.datetime
    config: WebhookConfig
    credentials: WebhookCredentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    target: typing.Optional[str] = None
    target_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Destination_AwsSqs(UniversalBaseModel):
    type: typing.Literal["aws_sqs"] = "aws_sqs"
    id: str
    topics: Topics
    filter: typing.Optional[Filter] = None
    disabled_at: typing.Optional[dt.datetime] = None
    created_at: dt.datetime
    updated_at: dt.datetime
    config: AwssqsConfig
    credentials: AwssqsCredentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    target: typing.Optional[str] = None
    target_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Destination_Rabbitmq(UniversalBaseModel):
    type: typing.Literal["rabbitmq"] = "rabbitmq"
    id: str
    topics: Topics
    filter: typing.Optional[Filter] = None
    disabled_at: typing.Optional[dt.datetime] = None
    created_at: dt.datetime
    updated_at: dt.datetime
    config: RabbitMqConfig
    credentials: RabbitMqCredentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    target: typing.Optional[str] = None
    target_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Destination_Hookdeck(UniversalBaseModel):
    type: typing.Literal["hookdeck"] = "hookdeck"
    id: str
    topics: Topics
    filter: typing.Optional[Filter] = None
    disabled_at: typing.Optional[dt.datetime] = None
    created_at: dt.datetime
    updated_at: typing.Optional[dt.datetime] = None
    config: typing.Optional[typing.Any] = None
    credentials: HookdeckCredentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    target: typing.Optional[str] = None
    target_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Destination_AwsKinesis(UniversalBaseModel):
    type: typing.Literal["aws_kinesis"] = "aws_kinesis"
    id: str
    topics: Topics
    filter: typing.Optional[Filter] = None
    disabled_at: typing.Optional[dt.datetime] = None
    created_at: dt.datetime
    updated_at: dt.datetime
    config: AwsKinesisConfig
    credentials: AwsKinesisCredentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    target: typing.Optional[str] = None
    target_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Destination_AzureServicebus(UniversalBaseModel):
    type: typing.Literal["azure_servicebus"] = "azure_servicebus"
    id: str
    topics: Topics
    filter: typing.Optional[Filter] = None
    disabled_at: typing.Optional[dt.datetime] = None
    created_at: dt.datetime
    updated_at: typing.Optional[dt.datetime] = None
    config: AzureServiceBusConfig
    credentials: AzureServiceBusCredentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    target: typing.Optional[str] = None
    target_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Destination_AwsS3(UniversalBaseModel):
    type: typing.Literal["aws_s3"] = "aws_s3"
    id: str
    topics: Topics
    filter: typing.Optional[Filter] = None
    disabled_at: typing.Optional[dt.datetime] = None
    created_at: dt.datetime
    updated_at: dt.datetime
    config: Awss3Config
    credentials: Awss3Credentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    target: typing.Optional[str] = None
    target_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Destination_GcpPubsub(UniversalBaseModel):
    type: typing.Literal["gcp_pubsub"] = "gcp_pubsub"
    id: str
    topics: Topics
    filter: typing.Optional[Filter] = None
    disabled_at: typing.Optional[dt.datetime] = None
    created_at: dt.datetime
    updated_at: dt.datetime
    config: GcpPubSubConfig
    credentials: GcpPubSubCredentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    target: typing.Optional[str] = None
    target_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Destination_Kafka(UniversalBaseModel):
    type: typing.Literal["kafka"] = "kafka"
    id: str
    topics: Topics
    filter: typing.Optional[Filter] = None
    disabled_at: typing.Optional[dt.datetime] = None
    created_at: dt.datetime
    updated_at: dt.datetime
    config: KafkaConfig
    credentials: KafkaCredentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    target: typing.Optional[str] = None
    target_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Destination = typing_extensions.Annotated[
    typing.Union[
        Destination_Webhook,
        Destination_AwsSqs,
        Destination_Rabbitmq,
        Destination_Hookdeck,
        Destination_AwsKinesis,
        Destination_AzureServicebus,
        Destination_AwsS3,
        Destination_GcpPubsub,
        Destination_Kafka,
    ],
    pydantic.Field(discriminator="type"),
]
