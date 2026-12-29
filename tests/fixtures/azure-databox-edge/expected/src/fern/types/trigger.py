

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .arm_base_model import ArmBaseModel
from .trigger_kind import TriggerKind


class Trigger(ArmBaseModel):
    """
    Trigger details.
    """

    kind: TriggerKind = pydantic.Field()
    """
    Trigger Kind.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
