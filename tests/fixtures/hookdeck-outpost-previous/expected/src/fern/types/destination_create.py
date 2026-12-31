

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


class DestinationCreate_Webhook(UniversalBaseModel):
    type: typing.Literal["webhook"] = "webhook"
    id: typing.Optional[str] = None
    topics: Topics
    filter: typing.Optional[Filter] = None
    config: WebhookConfig
    credentials: typing.Optional[WebhookCredentials] = None
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    disabled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DestinationCreate_AwsSqs(UniversalBaseModel):
    type: typing.Literal["aws_sqs"] = "aws_sqs"
    id: typing.Optional[str] = None
    topics: Topics
    filter: typing.Optional[Filter] = None
    config: AwssqsConfig
    credentials: AwssqsCredentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    disabled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DestinationCreate_Rabbitmq(UniversalBaseModel):
    type: typing.Literal["rabbitmq"] = "rabbitmq"
    id: typing.Optional[str] = None
    topics: Topics
    filter: typing.Optional[Filter] = None
    config: RabbitMqConfig
    credentials: RabbitMqCredentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    disabled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DestinationCreate_Hookdeck(UniversalBaseModel):
    type: typing.Literal["hookdeck"] = "hookdeck"
    id: typing.Optional[str] = None
    topics: Topics
    filter: typing.Optional[Filter] = None
    config: typing.Optional[typing.Any] = None
    credentials: HookdeckCredentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    disabled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DestinationCreate_AwsKinesis(UniversalBaseModel):
    type: typing.Literal["aws_kinesis"] = "aws_kinesis"
    id: typing.Optional[str] = None
    topics: Topics
    filter: typing.Optional[Filter] = None
    config: AwsKinesisConfig
    credentials: AwsKinesisCredentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    disabled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DestinationCreate_AzureServicebus(UniversalBaseModel):
    type: typing.Literal["azure_servicebus"] = "azure_servicebus"
    id: typing.Optional[str] = None
    topics: Topics
    filter: typing.Optional[Filter] = None
    config: AzureServiceBusConfig
    credentials: AzureServiceBusCredentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    disabled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DestinationCreate_AwsS3(UniversalBaseModel):
    type: typing.Literal["aws_s3"] = "aws_s3"
    id: typing.Optional[str] = None
    topics: Topics
    filter: typing.Optional[Filter] = None
    config: Awss3Config
    credentials: Awss3Credentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    disabled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DestinationCreate_GcpPubsub(UniversalBaseModel):
    type: typing.Literal["gcp_pubsub"] = "gcp_pubsub"
    id: typing.Optional[str] = None
    topics: Topics
    filter: typing.Optional[Filter] = None
    config: GcpPubSubConfig
    credentials: GcpPubSubCredentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    disabled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DestinationCreate_Kafka(UniversalBaseModel):
    type: typing.Literal["kafka"] = "kafka"
    id: typing.Optional[str] = None
    topics: Topics
    filter: typing.Optional[Filter] = None
    config: KafkaConfig
    credentials: KafkaCredentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    disabled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


DestinationCreate = typing_extensions.Annotated[
    typing.Union[
        DestinationCreate_Webhook,
        DestinationCreate_AwsSqs,
        DestinationCreate_Rabbitmq,
        DestinationCreate_Hookdeck,
        DestinationCreate_AwsKinesis,
        DestinationCreate_AzureServicebus,
        DestinationCreate_AwsS3,
        DestinationCreate_GcpPubsub,
        DestinationCreate_Kafka,
    ],
    pydantic.Field(discriminator="type"),
]
