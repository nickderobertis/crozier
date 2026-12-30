

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .kafka_config_update_sasl_mechanism import KafkaConfigUpdateSaslMechanism
from .kafka_config_update_tls import KafkaConfigUpdateTls


class KafkaConfigUpdate(UniversalBaseModel):
    """
    Partial Kafka config for PATCH updates (RFC 7396 merge-patch).
    """

    brokers: typing.Optional[str] = pydantic.Field(default=None)
    """
    Comma-separated list of Kafka broker addresses.
    """

    topic: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Kafka topic to publish messages to.
    """

    sasl_mechanism: typing.Optional[KafkaConfigUpdateSaslMechanism] = pydantic.Field(default=None)
    """
    SASL authentication mechanism.
    """

    tls: typing.Optional[KafkaConfigUpdateTls] = pydantic.Field(default=None)
    """
    Whether to enable TLS for the connection.
    """

    partition_key_template: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional JMESPath template to extract the partition key from the event payload.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
