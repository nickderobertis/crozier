

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .branch_source_summary import BranchSourceSummary


class BranchListResponse(UniversalBaseModel):
    """
    Response model for the branches endpoint.

    Every entry is a run that has at least one derived child, newest parent
    first. Enriches only the parent runs (there are far fewer parents than
    derivations), so the branches view never fetches the whole run set.
    """

    sources: typing.List[BranchSourceSummary]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
