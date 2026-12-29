

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_status import RunStatus


class AnalysisQueryRequestSelection_Explicit(UniversalBaseModel):
    kind: typing.Literal["explicit"] = "explicit"
    run_ids: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AnalysisQueryRequestSelection_Filters(UniversalBaseModel):
    kind: typing.Literal["filters"] = "filters"
    scenario: typing.List[str]
    labels: typing.List[str]
    run_id_contains: typing.Optional[str] = None
    status: typing.Optional[RunStatus] = None
    contains_agent_id: typing.Optional[str] = None
    knob: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


AnalysisQueryRequestSelection = typing_extensions.Annotated[
    typing.Union[AnalysisQueryRequestSelection_Explicit, AnalysisQueryRequestSelection_Filters],
    pydantic.Field(discriminator="kind"),
]
