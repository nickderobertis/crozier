

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sync_change_entity import SyncChangeEntity
from .sync_change_op import SyncChangeOp


class SyncChange(UniversalBaseModel):
    entity: SyncChangeEntity
    entity_id: typing_extensions.Annotated[str, FieldMetadata(alias="entityId"), pydantic.Field(alias="entityId")]
    op: SyncChangeOp
    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
