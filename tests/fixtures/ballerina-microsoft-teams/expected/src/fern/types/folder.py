

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .folder_view import FolderView


class Folder(UniversalBaseModel):
    view: typing.Optional[FolderView] = pydantic.Field(default=None)
    """
    A collection of properties defining the recommended view for the folder
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    child_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="childCount"),
        pydantic.Field(
            alias="childCount", description="Number of children contained immediately within this container"
        ),
    ] = None
    """
    Number of children contained immediately within this container
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
