

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PrincipalModelPrincipalType(enum.StrEnum):
    AWS_RESOURCE = "AwsResource"
    HONEYBEE_AWS_RESOURCE_TEMPLATE = "HoneybeeAwsResourceTemplate"

    def visit(
        self, aws_resource: typing.Callable[[], T_Result], honeybee_aws_resource_template: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is PrincipalModelPrincipalType.AWS_RESOURCE:
            return aws_resource()
        if self is PrincipalModelPrincipalType.HONEYBEE_AWS_RESOURCE_TEMPLATE:
            return honeybee_aws_resource_template()
