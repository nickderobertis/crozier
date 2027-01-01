

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .remote_function_config import RemoteFunctionConfig


class AwsLambda(RemoteFunctionConfig):
    lambda_arn: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lambdaARN"),
        pydantic.Field(
            alias="lambdaARN",
            description="The ARN of the AWS lambda main function to be called for the respective operation.",
        ),
    ] = None
    """
    The ARN of the AWS lambda main function to be called for the respective operation.
    """

    role_arn: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="roleARN"),
        pydantic.Field(
            alias="roleARN",
            description="The ARN of an AWS IAM Role granting the permission to call the lambda function specified in {@link #lambdaARN}. The referenced role needs to allow this service to assume it by adding this service' role ARN as principle into its trust policy. See: [AWS Docs](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_terms-and-concepts.html#delegation)",
        ),
    ] = None
    """
    The ARN of an AWS IAM Role granting the permission to call the lambda function specified in {@link #lambdaARN}. The referenced role needs to allow this service to assume it by adding this service' role ARN as principle into its trust policy. See: [AWS Docs](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_terms-and-concepts.html#delegation)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
