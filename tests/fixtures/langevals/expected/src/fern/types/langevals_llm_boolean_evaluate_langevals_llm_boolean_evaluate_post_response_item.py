

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .money import Money


class LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem_Processed(UniversalBaseModel):
    status: typing.Literal["processed"] = "processed"
    score: float
    passed: typing.Optional[bool] = None
    details: typing.Optional[str] = None
    cost: typing.Optional[Money] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem_Skipped(UniversalBaseModel):
    status: typing.Literal["skipped"] = "skipped"
    details: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem_Error(UniversalBaseModel):
    status: typing.Literal["error"] = "error"
    error_type: str
    message: str
    traceback: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem = typing_extensions.Annotated[
    typing.Union[
        LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem_Processed,
        LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem_Skipped,
        LangevalsLlmBooleanEvaluateLangevalsLlmBooleanEvaluatePostResponseItem_Error,
    ],
    pydantic.Field(discriminator="status"),
]
