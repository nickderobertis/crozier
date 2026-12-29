

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AffiliationMember(UniversalBaseModel):
    alter_id: typing_extensions.Annotated[str, FieldMetadata(alias="alterId"), pydantic.Field(alias="alterId")]
    is_leader: typing_extensions.Annotated[bool, FieldMetadata(alias="isLeader"), pydantic.Field(alias="isLeader")]
    added_at: typing_extensions.Annotated[dt.datetime, FieldMetadata(alias="addedAt"), pydantic.Field(alias="addedAt")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
