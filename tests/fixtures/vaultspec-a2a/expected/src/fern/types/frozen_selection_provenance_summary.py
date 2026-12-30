

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .frozen_selection_provenance_summary_selection_source import FrozenSelectionProvenanceSummarySelectionSource


class FrozenSelectionProvenanceSummary(UniversalBaseModel):
    """
    Bounded admission layer that supplied one role's primary lane.
    """

    selection_source: FrozenSelectionProvenanceSummarySelectionSource

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
