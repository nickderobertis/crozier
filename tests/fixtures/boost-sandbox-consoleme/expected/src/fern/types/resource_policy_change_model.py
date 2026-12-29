

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .change_model import ChangeModel
from .policy_model import PolicyModel


class ResourcePolicyChangeModel(ChangeModel):
    arn: str
    source_change_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    the change model ID of the source change, that this change was generated from
    """

    supported: typing.Optional[bool] = pydantic.Field(default=None)
    """
    whether we currently support this type of resource policy change or not
    """

    policy: PolicyModel
    old_policy: typing.Optional[PolicyModel] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
