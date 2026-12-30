

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_summaries_response_api_version import RunSummariesResponseApiVersion
from .run_summaries_response_state import RunSummariesResponseState
from .run_summary_record import RunSummaryRecord


class RunSummariesResponse(UniversalBaseModel):
    """
    The history reading of the run listing.

    Answers ``state=all`` only. The default reading keeps
    :class:`ActiveRunsResponse` and its narrower record, so widening what history
    reports cannot disturb the certified discovery shape.

    ``total`` is not optional here: this reading walks the paginated store and
    always knows how many runs matched, which is what makes paging honest.
    """

    api_version: typing.Optional[RunSummariesResponseApiVersion] = None
    state: typing.Optional[RunSummariesResponseState] = None
    runs: typing.Optional[typing.List[RunSummaryRecord]] = None
    truncated: typing.Optional[bool] = None
    total: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
