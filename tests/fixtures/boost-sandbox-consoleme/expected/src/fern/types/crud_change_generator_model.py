

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .change_generator_model_generator_type import ChangeGeneratorModelGeneratorType
from .change_generator_model_principal import ChangeGeneratorModelPrincipal
from .change_generator_model_resource_arn import ChangeGeneratorModelResourceArn


class CrudChangeGeneratorModel(UniversalBaseModel):
    """
    uses Policy Sentry to generate a policy based on access levels
    """

    resource_arn: ChangeGeneratorModelResourceArn = pydantic.Field()
    """
    The ARN(s) of the resource being accessed. This is often SQS/SNS/S3/etc. ARNs. It is possible that the
    resource policies will need to be modified if the change is approved and successful.
    """

    action_groups: typing.List[str] = pydantic.Field()
    """
    Action groups
    """

    service_name: str
    principal: typing.Optional[ChangeGeneratorModelPrincipal] = None
    generator_type: ChangeGeneratorModelGeneratorType
    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    Version
    """

    user: typing.Optional[str] = pydantic.Field(default=None)
    """
    Email address of user creating the change
    """

    policy_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional policy name for the change, if applicable.
    """

    effect: typing.Optional[str] = pydantic.Field(default=None)
    """
    The effect. By default, this is allow
    """

    condition: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Optional condition for the change
    """

    service: typing.Optional[str] = None
    bucket_prefix: typing.Optional[str] = None
    policy: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Optional full policy statement provided by frontend
    """

    include_accounts: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    An array of accounts to include this policy on. This is only relevant for templated
    IAM roles. By default, the change will apply to all of the accounts the template is deployed to.
    """

    exclude_accounts: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    An array of accounts to explicitly exclude this policy on. This is only relevant for templated
    IAM roles. By default, exclude_accounts is null and the change will apply to all of the accounts
    """

    extra_actions: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    An array with a list of extra actions the user wants appended to the policy
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
