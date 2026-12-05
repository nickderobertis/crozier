

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SimEvent(UniversalBaseModel):
    """
    One discrete event (the SSE `data:` payload and MQTT `gatos/events` body).
    """

    ut: float
    type: str = pydantic.Field()
    """
    Event type (e.g. "situation-change", "staged", "docked", "flameout", "battery-depleted").
    """

    vessel: typing.Optional[str] = pydantic.Field(default=None)
    """
    The vessel concerned, or null for global events.
    """

    detail: str = pydantic.Field()
    """
    Human-readable detail (e.g. "Landed→Freefall").
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
