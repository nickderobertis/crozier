

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CreditHistoryEntry(UniversalBaseModel):
    id: typing.Optional[str] = None
    action: typing.Optional[str] = None
    cost: typing.Optional[int] = None
    balance_after: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="balanceAfter"), pydantic.Field(alias="balanceAfter")
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
