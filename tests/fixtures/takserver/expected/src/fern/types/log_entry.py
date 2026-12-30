

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LogEntry(UniversalBaseModel):
    id: typing.Optional[str] = None
    content: typing.Optional[str] = None
    creator_uid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="creatorUid"), pydantic.Field(alias="creatorUid")
    ] = None
    entry_uid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="entryUid"), pydantic.Field(alias="entryUid")
    ] = None
    mission_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="missionNames"), pydantic.Field(alias="missionNames")
    ] = None
    servertime: typing.Optional[dt.datetime] = None
    dtg: typing.Optional[dt.datetime] = None
    created: typing.Optional[dt.datetime] = None
    content_hashes: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="contentHashes"), pydantic.Field(alias="contentHashes")
    ] = None
    keywords: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
