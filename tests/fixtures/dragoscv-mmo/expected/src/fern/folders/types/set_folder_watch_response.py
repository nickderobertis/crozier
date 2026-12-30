

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.folder_config import FolderConfig
from ...types.watcher_status import WatcherStatus


class SetFolderWatchResponse(UniversalBaseModel):
    success: bool
    folders: typing.List[FolderConfig]
    watcher: typing.Optional[WatcherStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
