

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TopologyPosition(UniversalBaseModel):
    """
    Where a run sits in its team topology (recovery snapshot).

    Product-facing status speaks role vocabulary only: ``active_agent`` is
    the role currently working, never an internal LangGraph node name. The raw
    next-node projection lives in the internal recovery snapshot
    (``thread/snapshots.py``), not this contract; ``next_nodes`` was dropped
    from the v1 surface.
    """

    team_preset: typing.Optional[str] = None
    active_agent: typing.Optional[str] = None
    pause_cause: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
