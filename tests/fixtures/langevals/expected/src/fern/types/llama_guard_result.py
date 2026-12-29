

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .llama_guard_result_status import LlamaGuardResultStatus
from .money import Money


class LlamaGuardResult(UniversalBaseModel):
    status: typing.Optional[LlamaGuardResultStatus] = None
    score: float = pydantic.Field()
    """
    How many violations were found in the content
    """

    passed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true then the content is safe according to policy, if false then it is unsafe.
    """

    details: typing.Optional[str] = pydantic.Field(default=None)
    """
    Short human-readable description of the result
    """

    cost: typing.Optional[Money] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
