

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .custom import Custom
from .id_read_only import IdReadOnly
from .label import Label
from .metadata import Metadata
from .time_created import TimeCreated
from .time_updated import TimeUpdated
from .url import Url


class Location(UniversalBaseModel):
    custom: typing.Optional[Custom] = None
    id: typing.Optional[IdReadOnly] = None
    label: typing.Optional[Label] = None
    metadata: typing.Optional[Metadata] = None
    time_created: typing.Optional[TimeCreated] = None
    time_updated: typing.Optional[TimeUpdated] = None
    url: typing.Optional[Url] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
