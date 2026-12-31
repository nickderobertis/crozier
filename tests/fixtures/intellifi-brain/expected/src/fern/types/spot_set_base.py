

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .id_read_only import IdReadOnly
from .time_created import TimeCreated
from .time_updated import TimeUpdated


class SpotSetBase(UniversalBaseModel):
    created_by: typing.Optional[str] = pydantic.Field(default=None)
    """
    Who was responsible for the creation of this spot list. Value determines who's allowed to manages this object.
    """

    id: typing.Optional[IdReadOnly] = None
    setid: typing.Optional[int] = pydantic.Field(default=None)
    """
    Spot set unique identifier. Must be unique within a single device
    """

    spot_id: typing.Optional[IdReadOnly] = None
    time_created: typing.Optional[TimeCreated] = None
    time_updated: typing.Optional[TimeUpdated] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
