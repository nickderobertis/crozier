

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .library_index_row import LibraryIndexRow


class LibraryIndex(UniversalBaseModel):
    revision: int = pydantic.Field()
    """
    Current libraryEtag; pass back as since.
    """

    full: bool
    items: typing.List[LibraryIndexRow]
    removed: typing.List[str] = pydantic.Field()
    """
    File ids removed since `since` (empty on a full response).
    """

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
