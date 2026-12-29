

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .principal_model import PrincipalModel


class AwsResourcePrincipalModel(PrincipalModel):
    principal_arn: str = pydantic.Field()
    """
    The principal (Source ARN) associated with the Change. This is most commomly an IAM role ARN.
    The principal ARN is associated with the entity whose policy will be modified if the change is
    approved and successful.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
