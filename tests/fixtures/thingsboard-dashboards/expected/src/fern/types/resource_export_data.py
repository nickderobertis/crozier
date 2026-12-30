

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .resource_export_data_sub_type import ResourceExportDataSubType
from .resource_export_data_type import ResourceExportDataType


class ResourceExportData(UniversalBaseModel):
    link: typing.Optional[str] = None
    title: typing.Optional[str] = None
    type: typing.Optional[ResourceExportDataType] = None
    sub_type: typing_extensions.Annotated[
        typing.Optional[ResourceExportDataSubType], FieldMetadata(alias="subType"), pydantic.Field(alias="subType")
    ] = None
    resource_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="resourceKey"), pydantic.Field(alias="resourceKey")
    ] = None
    file_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fileName"), pydantic.Field(alias="fileName")
    ] = None
    public_resource_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publicResourceKey"), pydantic.Field(alias="publicResourceKey")
    ] = None
    is_public: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isPublic"), pydantic.Field(alias="isPublic")
    ] = None
    media_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="mediaType"), pydantic.Field(alias="mediaType")
    ] = None
    data: typing.Optional[str] = None
    public: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
