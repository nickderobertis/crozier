

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .leg import Leg


class Room(UniversalBaseModel):
    instance_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Instance identifier
    """

    id: str = pydantic.Field()
    """
    Room identifier
    """

    app_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Application identifier for event stream filtering.
    """

    sample_rate: int = pydantic.Field()
    """
    Mixer sample rate in Hz (8000, 16000, or 48000).
    """

    participants: typing.List[Leg] = pydantic.Field()
    """
    Legs currently in this room
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
