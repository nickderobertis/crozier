

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Event(UniversalBaseModel):
    id: typing.Optional[str] = None
    event_type: str
    data: typing.Dict[str, typing.Any]
    ingested_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The time the event was ingested
    """

    unique_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique id used to de-duplication
    """

    created_at: typing.Optional[int] = None
    updated_at: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
