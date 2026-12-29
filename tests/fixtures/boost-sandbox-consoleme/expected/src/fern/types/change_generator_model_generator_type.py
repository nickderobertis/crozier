

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChangeGeneratorModelGeneratorType(enum.StrEnum):
    ADVANCED = "advanced"
    CRUD_LOOKUP = "crud_lookup"
    EC2 = "ec2"
    GENERIC = "generic"
    RDS = "rds"
    ROUTE53 = "route53"
    S3 = "s3"
    SES = "ses"
    SNS = "sns"
    SQS = "sqs"
    STS = "sts"
    CUSTOM_IAM = "custom_iam"

    def visit(
        self,
        advanced: typing.Callable[[], T_Result],
        crud_lookup: typing.Callable[[], T_Result],
        ec2: typing.Callable[[], T_Result],
        generic: typing.Callable[[], T_Result],
        rds: typing.Callable[[], T_Result],
        route53: typing.Callable[[], T_Result],
        s3: typing.Callable[[], T_Result],
        ses: typing.Callable[[], T_Result],
        sns: typing.Callable[[], T_Result],
        sqs: typing.Callable[[], T_Result],
        sts: typing.Callable[[], T_Result],
        custom_iam: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChangeGeneratorModelGeneratorType.ADVANCED:
            return advanced()
        if self is ChangeGeneratorModelGeneratorType.CRUD_LOOKUP:
            return crud_lookup()
        if self is ChangeGeneratorModelGeneratorType.EC2:
            return ec2()
        if self is ChangeGeneratorModelGeneratorType.GENERIC:
            return generic()
        if self is ChangeGeneratorModelGeneratorType.RDS:
            return rds()
        if self is ChangeGeneratorModelGeneratorType.ROUTE53:
            return route53()
        if self is ChangeGeneratorModelGeneratorType.S3:
            return s3()
        if self is ChangeGeneratorModelGeneratorType.SES:
            return ses()
        if self is ChangeGeneratorModelGeneratorType.SNS:
            return sns()
        if self is ChangeGeneratorModelGeneratorType.SQS:
            return sqs()
        if self is ChangeGeneratorModelGeneratorType.STS:
            return sts()
        if self is ChangeGeneratorModelGeneratorType.CUSTOM_IAM:
            return custom_iam()
