

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .condition_spec_left import ConditionSpecLeft
from .condition_spec_operator import ConditionSpecOperator
from .condition_spec_right import ConditionSpecRight


class ConditionSpec(UniversalBaseModel):
    """
    Versioned, deterministic condition evaluated without an LLM.
    """

    version: typing.Optional[int] = None
    left: ConditionSpecLeft
    operator: ConditionSpecOperator
    right: ConditionSpecRight

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
