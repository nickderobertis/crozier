

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .action import Action
from .change_model import ChangeModel
from .policy_model import PolicyModel


class InlinePolicyChangeModel(ChangeModel):
    policy_name: typing.Optional[str] = None
    new: typing.Optional[bool] = None
    action: typing.Optional[Action] = None
    policy: typing.Optional[PolicyModel] = None
    old_policy: typing.Optional[PolicyModel] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
