

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .aws_kinesis_config_update import AwsKinesisConfigUpdate
from .aws_kinesis_credentials_update import AwsKinesisCredentialsUpdate
from .awss3config_update import Awss3ConfigUpdate
from .awss3credentials_update import Awss3CredentialsUpdate
from .awssqs_config_update import AwssqsConfigUpdate
from .awssqs_credentials_update import AwssqsCredentialsUpdate
from .azure_service_bus_config_update import AzureServiceBusConfigUpdate
from .azure_service_bus_credentials_update import AzureServiceBusCredentialsUpdate
from .filter import Filter
from .gcp_pub_sub_config_update import GcpPubSubConfigUpdate
from .gcp_pub_sub_credentials_update import GcpPubSubCredentialsUpdate
from .hookdeck_credentials_update import HookdeckCredentialsUpdate
from .kafka_config_update import KafkaConfigUpdate
from .kafka_credentials_update import KafkaCredentialsUpdate
from .rabbit_mq_config_update import RabbitMqConfigUpdate
from .rabbit_mq_credentials_update import RabbitMqCredentialsUpdate
from .topics import Topics
from .webhook_config_update import WebhookConfigUpdate
from .webhook_credentials_update import WebhookCredentialsUpdate


class DestinationUpdate_Webhook(UniversalBaseModel):
    type: typing.Literal["webhook"] = "webhook"
    topics: typing.Optional[Topics] = None
    filter: typing.Optional[Filter] = None
    config: typing.Optional[WebhookConfigUpdate] = None
    credentials: typing.Optional[WebhookCredentialsUpdate] = None
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    disabled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DestinationUpdate_AwsSqs(UniversalBaseModel):
    type: typing.Literal["aws_sqs"] = "aws_sqs"
    topics: typing.Optional[Topics] = None
    filter: typing.Optional[Filter] = None
    config: typing.Optional[AwssqsConfigUpdate] = None
    credentials: typing.Optional[AwssqsCredentialsUpdate] = None
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    disabled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DestinationUpdate_Rabbitmq(UniversalBaseModel):
    type: typing.Literal["rabbitmq"] = "rabbitmq"
    topics: typing.Optional[Topics] = None
    filter: typing.Optional[Filter] = None
    config: typing.Optional[RabbitMqConfigUpdate] = None
    credentials: typing.Optional[RabbitMqCredentialsUpdate] = None
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    disabled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DestinationUpdate_Hookdeck(UniversalBaseModel):
    type: typing.Literal["hookdeck"] = "hookdeck"
    topics: typing.Optional[Topics] = None
    filter: typing.Optional[Filter] = None
    credentials: typing.Optional[HookdeckCredentialsUpdate] = None
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    disabled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DestinationUpdate_AwsKinesis(UniversalBaseModel):
    type: typing.Literal["aws_kinesis"] = "aws_kinesis"
    topics: typing.Optional[Topics] = None
    filter: typing.Optional[Filter] = None
    config: typing.Optional[AwsKinesisConfigUpdate] = None
    credentials: typing.Optional[AwsKinesisCredentialsUpdate] = None
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    disabled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DestinationUpdate_AzureServicebus(UniversalBaseModel):
    type: typing.Literal["azure_servicebus"] = "azure_servicebus"
    topics: typing.Optional[Topics] = None
    filter: typing.Optional[Filter] = None
    config: typing.Optional[AzureServiceBusConfigUpdate] = None
    credentials: typing.Optional[AzureServiceBusCredentialsUpdate] = None
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    disabled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DestinationUpdate_AwsS3(UniversalBaseModel):
    type: typing.Literal["aws_s3"] = "aws_s3"
    topics: typing.Optional[Topics] = None
    filter: typing.Optional[Filter] = None
    config: typing.Optional[Awss3ConfigUpdate] = None
    credentials: typing.Optional[Awss3CredentialsUpdate] = None
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    disabled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DestinationUpdate_GcpPubsub(UniversalBaseModel):
    type: typing.Literal["gcp_pubsub"] = "gcp_pubsub"
    topics: typing.Optional[Topics] = None
    filter: typing.Optional[Filter] = None
    config: typing.Optional[GcpPubSubConfigUpdate] = None
    credentials: typing.Optional[GcpPubSubCredentialsUpdate] = None
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    disabled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DestinationUpdate_Kafka(UniversalBaseModel):
    type: typing.Literal["kafka"] = "kafka"
    topics: typing.Optional[Topics] = None
    filter: typing.Optional[Filter] = None
    config: typing.Optional[KafkaConfigUpdate] = None
    credentials: typing.Optional[KafkaCredentialsUpdate] = None
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    disabled_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


DestinationUpdate = typing_extensions.Annotated[
    typing.Union[
        DestinationUpdate_Webhook,
        DestinationUpdate_AwsSqs,
        DestinationUpdate_Rabbitmq,
        DestinationUpdate_Hookdeck,
        DestinationUpdate_AwsKinesis,
        DestinationUpdate_AzureServicebus,
        DestinationUpdate_AwsS3,
        DestinationUpdate_GcpPubsub,
        DestinationUpdate_Kafka,
    ],
    pydantic.Field(discriminator="type"),
]
