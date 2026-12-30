

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .folder_config import FolderConfig


class ServerInfo(UniversalBaseModel):
    hostname: str
    platform: str
    arch: str
    cpus: int
    total_memory: typing_extensions.Annotated[
        int, FieldMetadata(alias="totalMemory"), pydantic.Field(alias="totalMemory")
    ]
    free_memory: typing_extensions.Annotated[int, FieldMetadata(alias="freeMemory"), pydantic.Field(alias="freeMemory")]
    folders: typing.List[FolderConfig]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
