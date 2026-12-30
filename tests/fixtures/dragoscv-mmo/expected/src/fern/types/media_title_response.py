

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .availability import Availability
from .library_index_row import LibraryIndexRow
from .progress_entry import ProgressEntry
from .title_details import TitleDetails


class MediaTitleResponse(UniversalBaseModel):
    title: TitleDetails
    availability: Availability
    files: typing.List[LibraryIndexRow]
    progress: typing.List[ProgressEntry]
    server_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="serverId"), pydantic.Field(alias="serverId")
    ] = None
    server_name: typing_extensions.Annotated[str, FieldMetadata(alias="serverName"), pydantic.Field(alias="serverName")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
