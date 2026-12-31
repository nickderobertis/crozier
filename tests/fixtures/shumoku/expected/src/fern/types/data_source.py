

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .data_source_status import DataSourceStatus


class DataSource(UniversalBaseModel):
    id: str
    name: str
    type: str
    config_json: typing_extensions.Annotated[str, FieldMetadata(alias="configJson"), pydantic.Field(alias="configJson")]
    status: DataSourceStatus
    status_message: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="statusMessage"), pydantic.Field(alias="statusMessage")
    ] = None
    last_checked_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lastCheckedAt"), pydantic.Field(alias="lastCheckedAt")
    ] = None
    fail_count: typing_extensions.Annotated[int, FieldMetadata(alias="failCount"), pydantic.Field(alias="failCount")]
    created_at: typing_extensions.Annotated[int, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    updated_at: typing_extensions.Annotated[int, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
