

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .directory_event_item import DirectoryEventItem
from .directory_snapshot import DirectorySnapshot


class DirectoryAccessResponse(UniversalBaseModel):
    events: typing.List[DirectoryEventItem]
    snapshot: typing.Optional[DirectorySnapshot] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
