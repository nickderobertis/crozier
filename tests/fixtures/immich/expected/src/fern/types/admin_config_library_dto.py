

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .admin_config_library_scan_dto import AdminConfigLibraryScanDto
from .admin_config_library_watch_dto import AdminConfigLibraryWatchDto


class AdminConfigLibraryDto(UniversalBaseModel):
    scan: AdminConfigLibraryScanDto
    watch: AdminConfigLibraryWatchDto

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
