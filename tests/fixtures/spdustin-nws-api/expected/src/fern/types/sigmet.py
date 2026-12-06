

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .atsu_identifier import AtsuIdentifier


class Sigmet(UniversalBaseModel):
    id: typing.Optional[str] = None
    issue_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="issueTime"), pydantic.Field(alias="issueTime")
    ] = None
    fir: typing.Optional[str] = None
    atsu: typing.Optional[AtsuIdentifier] = None
    sequence: typing.Optional[str] = None
    phenomenon: typing.Optional[str] = None
    start: typing.Optional[dt.datetime] = None
    end: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
