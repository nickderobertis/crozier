

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DockingSnapshot(UniversalBaseModel):
    index: int
    docked: bool
    docked_to_part: typing.Optional[str] = None
    pushoff_impulse_ns: typing.Optional[float] = pydantic.Field(default=None)
    """
    Separation impulse the port applies on undock, newton-seconds N·s (stock 7000; live-settable via the debug knob). KSA 2026.6.9.4750 renamed this from force (N) to impulse (N·s).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
