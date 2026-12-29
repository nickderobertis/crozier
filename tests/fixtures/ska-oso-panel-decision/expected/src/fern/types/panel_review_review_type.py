

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .conflict import Conflict
from .feasibility_status import FeasibilityStatus


class PanelReviewReviewType_ScienceReview(UniversalBaseModel):
    kind: typing.Literal["Science Review"] = "Science Review"
    rank: typing.Optional[int] = None
    conflict: Conflict
    excluded_from_decision: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PanelReviewReviewType_TechnicalReview(UniversalBaseModel):
    kind: typing.Literal["Technical Review"] = "Technical Review"
    is_feasible: typing.Optional[FeasibilityStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


PanelReviewReviewType = typing_extensions.Annotated[
    typing.Union[PanelReviewReviewType_ScienceReview, PanelReviewReviewType_TechnicalReview],
    pydantic.Field(discriminator="kind"),
]
