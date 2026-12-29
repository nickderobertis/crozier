

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .change_model import ChangeModel
from .policy_model import PolicyModel


class AssumeRolePolicyChangeModel(ChangeModel):
    policy: typing.Optional[PolicyModel] = None
    old_policy: typing.Optional[PolicyModel] = None
    source_change_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    the change model ID of the source change, that this change was generated from
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
