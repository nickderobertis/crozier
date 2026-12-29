

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .table_overview_out import TableOverviewOut
from .table_overview_state_status import TableOverviewStateStatus


class TableOverviewState(UniversalBaseModel):
    """
    Whether there is an overview for this table, and if not, why not.

    A wrapper rather than "200 or 404", because "nobody has asked for one" and
    "one is being written right now" are different answers and the client acts
    on each differently: the first means start one, the second means keep
    waiting. Told apart by a 404 alone, a card either gives up on a slow model
    or spins forever on a dead one.
    """

    status: TableOverviewStateStatus
    overview: typing.Optional[TableOverviewOut] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
