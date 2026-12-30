

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .kafka_config_sasl_mechanism import KafkaConfigSaslMechanism
from .kafka_config_tls import KafkaConfigTls


class KafkaConfig(UniversalBaseModel):
    brokers: str = pydantic.Field()
    """
    Comma-separated list of Kafka broker addresses.
    """

    topic: str = pydantic.Field()
    """
    The Kafka topic to publish messages to.
    """

    sasl_mechanism: KafkaConfigSaslMechanism = pydantic.Field()
    """
    SASL authentication mechanism.
    """

    tls: typing.Optional[KafkaConfigTls] = pydantic.Field(default=None)
    """
    Whether to enable TLS for the connection.
    """

    partition_key_template: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional JMESPath template to extract the partition key from the event payload. Defaults to the event ID.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
