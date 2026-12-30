

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .live_overview_state_status import LiveOverviewStateStatus
from .table_overview_out import TableOverviewOut


class LiveOverviewState(UniversalBaseModel):
    """
    Whether there is an overview for this exact page, and if not, why not.

    The same three answers as `TableOverviewState`, plus the key. `digest` is
    computed server-side from the outline and handed back so the client can poll
    without reposting the page or reimplementing the hash -- getting a SHA-256
    over the same bytes in the browser to agree with Python is a thing that only
    ever fails silently, and the failure looks like an overview that never
    arrives.
    """

    status: LiveOverviewStateStatus
    digest: str = pydantic.Field()
    """
    Poll GET /api/compare/overview with this.
    """

    overview: typing.Optional[TableOverviewOut] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
