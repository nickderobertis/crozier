

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ChangeHistory(UniversalBaseModel):
    id: int
    date_created: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="dateCreated"), pydantic.Field(alias="dateCreated")
    ]
    user: typing.Optional[str] = None
    version: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
