

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .bridge_view_direction import BridgeViewDirection


class BridgeView(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Bridge identifier
    """

    room_id: str = pydantic.Field()
    """
    The peer room joined to the room in the path
    """

    direction: BridgeViewDirection = pydantic.Field()
    """
    Audio flow relative to the room in the path: bidirectional, send, receive, or none.
    """

    sample_rate: int = pydantic.Field()
    """
    Shared mixer sample rate in Hz (both rooms must match).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
