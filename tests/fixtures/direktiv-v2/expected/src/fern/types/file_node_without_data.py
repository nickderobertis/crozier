

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .file_node_without_data_type import FileNodeWithoutDataType


class FileNodeWithoutData(UniversalBaseModel):
    """
    filesystem node data
    """

    path: typing.Optional[str] = pydantic.Field(default=None)
    """
    path of the node
    """

    type: typing.Optional[FileNodeWithoutDataType] = pydantic.Field(default=None)
    """
    type of the node
    """

    mime_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mimeType"),
        pydantic.Field(alias="mimeType", description="(only with type != directory) mime type of the file content"),
    ] = None
    """
    (only with type != directory) mime type of the file content
    """

    size: typing.Optional[float] = pydantic.Field(default=None)
    """
    (only with type != directory) file size in bytes
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="timestamp of node creation date"),
    ] = None
    """
    timestamp of node creation date
    """

    updated_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt", description="timestamp of node last updating date"),
    ] = None
    """
    timestamp of node last updating date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
