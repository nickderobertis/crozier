

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_summary import RunSummary


class RunListResponse(UniversalBaseModel):
    """
    Response model for the paginated runs endpoint.

    ``runs`` is one page (newest-first); ``total`` is the number of runs
    matching the request's filters before paging, for the load-more UI.
    ``next_cursor`` is the opaque keyset cursor to pass back for the following
    page, or ``None`` when the returned page is the last one.
    """

    runs: typing.List[RunSummary]
    total: int
    next_cursor: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
