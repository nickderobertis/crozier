

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_summary import RunSummary


class BranchSourceSummary(UniversalBaseModel):
    """
    One source run that has been used as a derivation parent.

    ``source_run`` is the parent's full summary; ``derived_count`` is how many
    runs (replace-agent, fork-at-round, cross-run-replace-agent source A)
    branch from it.
    """

    source_run: RunSummary
    derived_count: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
