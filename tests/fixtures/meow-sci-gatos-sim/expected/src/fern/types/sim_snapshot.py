

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .accessor_health import AccessorHealth
from .body_snapshot import BodySnapshot
from .sim_event import SimEvent
from .system_snapshot import SystemSnapshot
from .vessel_snapshot import VesselSnapshot


class SimSnapshot(UniversalBaseModel):
    sequence: int
    ut_seconds: float
    warp_factor: float
    active_vessel_id: typing.Optional[str] = None
    vessels: typing.List[VesselSnapshot]
    new_events: typing.List[SimEvent]
    game_version: str
    sample_rate_hz: float
    accessors: typing.List[AccessorHealth]
    sim_dt_seconds: typing.Optional[float] = None
    warp_speeds: typing.Optional[typing.List[float]] = None
    auto_warp_active: typing.Optional[bool] = None
    auto_warp_target_ut: typing.Optional[float] = None
    bodies: typing.Optional[typing.List[BodySnapshot]] = None
    system: typing.Optional[SystemSnapshot] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
