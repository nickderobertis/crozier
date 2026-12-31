

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class StatusHistoryEntry(UniversalBaseModel):
    id: typing.Optional[str] = None
    errand_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="errandId"), pydantic.Field(alias="errandId")
    ] = None
    from_status: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fromStatus"), pydantic.Field(alias="fromStatus")
    ] = None
    to_status: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="toStatus"), pydantic.Field(alias="toStatus")
    ] = None
    changed_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="changedBy"), pydantic.Field(alias="changedBy")
    ] = None
    changed_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="changedAt"), pydantic.Field(alias="changedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
