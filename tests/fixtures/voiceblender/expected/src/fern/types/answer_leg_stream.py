

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AnswerLegStream(UniversalBaseModel):
    room_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Room to mix this stream into once the answer is negotiated. May differ from the room the leg itself joins.
    """

    role: typing.Optional[str] = pydantic.Field(default=None)
    """
    Routing role for this stream inside its room.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
