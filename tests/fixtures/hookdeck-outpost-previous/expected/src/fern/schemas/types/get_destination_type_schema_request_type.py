

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetDestinationTypeSchemaRequestType(enum.StrEnum):
    WEBHOOK = "webhook"
    AWS_SQS = "aws_sqs"
    RABBITMQ = "rabbitmq"
    HOOKDECK = "hookdeck"
    AWS_KINESIS = "aws_kinesis"
    AZURE_SERVICEBUS = "azure_servicebus"
    AWS_S3 = "aws_s3"
    GCP_PUBSUB = "gcp_pubsub"
    KAFKA = "kafka"

    def visit(
        self,
        webhook: typing.Callable[[], T_Result],
        aws_sqs: typing.Callable[[], T_Result],
        rabbitmq: typing.Callable[[], T_Result],
        hookdeck: typing.Callable[[], T_Result],
        aws_kinesis: typing.Callable[[], T_Result],
        azure_servicebus: typing.Callable[[], T_Result],
        aws_s3: typing.Callable[[], T_Result],
        gcp_pubsub: typing.Callable[[], T_Result],
        kafka: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetDestinationTypeSchemaRequestType.WEBHOOK:
            return webhook()
        if self is GetDestinationTypeSchemaRequestType.AWS_SQS:
            return aws_sqs()
        if self is GetDestinationTypeSchemaRequestType.RABBITMQ:
            return rabbitmq()
        if self is GetDestinationTypeSchemaRequestType.HOOKDECK:
            return hookdeck()
        if self is GetDestinationTypeSchemaRequestType.AWS_KINESIS:
            return aws_kinesis()
        if self is GetDestinationTypeSchemaRequestType.AZURE_SERVICEBUS:
            return azure_servicebus()
        if self is GetDestinationTypeSchemaRequestType.AWS_S3:
            return aws_s3()
        if self is GetDestinationTypeSchemaRequestType.GCP_PUBSUB:
            return gcp_pubsub()
        if self is GetDestinationTypeSchemaRequestType.KAFKA:
            return kafka()
