

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_protobuf_timestamp import GoogleProtobufTimestamp


class HungergamesV1SeasonInfo(UniversalBaseModel):
    id: typing.Optional[str] = None
    number: typing.Optional[int] = None
    started_at: typing.Optional[GoogleProtobufTimestamp] = None
    ended_at: typing.Optional[GoogleProtobufTimestamp] = pydantic.Field(default=None)
    """
    Absent if the season is still active.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
