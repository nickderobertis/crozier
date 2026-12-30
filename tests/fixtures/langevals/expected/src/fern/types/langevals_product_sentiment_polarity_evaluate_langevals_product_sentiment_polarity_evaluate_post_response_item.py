

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .money import Money


class LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem_Processed(
    UniversalBaseModel
):
    status: typing.Literal["processed"] = "processed"
    score: float
    passed: typing.Optional[bool] = None
    details: typing.Optional[str] = None
    cost: typing.Optional[Money] = None
    raw_response: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem_Skipped(
    UniversalBaseModel
):
    status: typing.Literal["skipped"] = "skipped"
    details: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem_Error(
    UniversalBaseModel
):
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


LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem = typing_extensions.Annotated[
    typing.Union[
        LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem_Processed,
        LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem_Skipped,
        LangevalsProductSentimentPolarityEvaluateLangevalsProductSentimentPolarityEvaluatePostResponseItem_Error,
    ],
    pydantic.Field(discriminator="status"),
]
