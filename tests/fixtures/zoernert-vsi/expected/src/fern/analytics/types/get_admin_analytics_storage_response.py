

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_admin_analytics_storage_response_top_file_types_item import GetAdminAnalyticsStorageResponseTopFileTypesItem


class GetAdminAnalyticsStorageResponse(UniversalBaseModel):
    total_files: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalFiles"), pydantic.Field(alias="totalFiles")
    ] = None
    avg_file_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="avgFileSize"), pydantic.Field(alias="avgFileSize")
    ] = None
    total_storage: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalStorage"), pydantic.Field(alias="totalStorage")
    ] = None
    users_with_storage: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="usersWithStorage"), pydantic.Field(alias="usersWithStorage")
    ] = None
    top_file_types: typing_extensions.Annotated[
        typing.Optional[typing.List[GetAdminAnalyticsStorageResponseTopFileTypesItem]],
        FieldMetadata(alias="topFileTypes"),
        pydantic.Field(alias="topFileTypes"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
