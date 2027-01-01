

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FileSystemInfo(UniversalBaseModel):
    last_accessed_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastAccessedDateTime"),
        pydantic.Field(
            alias="lastAccessedDateTime",
            description="The UTC date and time the file was last accessed. Available for the recent file list only",
        ),
    ] = None
    """
    The UTC date and time the file was last accessed. Available for the recent file list only
    """

    last_modified_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastModifiedDateTime"),
        pydantic.Field(
            alias="lastModifiedDateTime", description="The UTC date and time the file was last modified on a client"
        ),
    ] = None
    """
    The UTC date and time the file was last modified on a client
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    created_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="createdDateTime"),
        pydantic.Field(alias="createdDateTime", description="The UTC date and time the file was created on a client"),
    ] = None
    """
    The UTC date and time the file was created on a client
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
