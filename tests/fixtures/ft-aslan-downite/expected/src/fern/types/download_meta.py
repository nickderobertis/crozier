

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DownloadMeta(UniversalBaseModel):
    schema_: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="$schema"),
        pydantic.Field(alias="$schema", description="A URL to the JSON Schema for this object."),
    ] = None
    """
    A URL to the JSON Schema for this object.
    """

    existing_download_id: typing_extensions.Annotated[
        int, FieldMetadata(alias="existingDownloadId"), pydantic.Field(alias="existingDownloadId")
    ]
    file_name: typing_extensions.Annotated[str, FieldMetadata(alias="fileName"), pydantic.Field(alias="fileName")]
    file_type: typing_extensions.Annotated[str, FieldMetadata(alias="fileType"), pydantic.Field(alias="fileType")]
    is_exist: typing_extensions.Annotated[bool, FieldMetadata(alias="isExist"), pydantic.Field(alias="isExist")]
    is_range_allowed: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isRangeAllowed"), pydantic.Field(alias="isRangeAllowed")
    ]
    total_size: typing_extensions.Annotated[int, FieldMetadata(alias="totalSize"), pydantic.Field(alias="totalSize")]
    url: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
