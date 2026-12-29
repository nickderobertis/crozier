

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ReadAclPolicyResponseData(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    The name of the policy.
    """

    policy: str = pydantic.Field()
    """
    The rules of the policy.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
