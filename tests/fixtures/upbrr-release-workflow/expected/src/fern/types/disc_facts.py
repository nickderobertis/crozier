

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .disc_item_facts import DiscItemFacts


class DiscFacts(UniversalBaseModel):
    dvdvob_set: typing_extensions.Annotated[str, FieldMetadata(alias="DVDVOBSet"), pydantic.Field(alias="DVDVOBSet")]
    duration_seconds: typing_extensions.Annotated[
        float, FieldMetadata(alias="DurationSeconds"), pydantic.Field(alias="DurationSeconds")
    ]
    items: typing_extensions.Annotated[
        typing.List[DiscItemFacts], FieldMetadata(alias="Items"), pydantic.Field(alias="Items")
    ]
    playlist_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="PlaylistCount"), pydantic.Field(alias="PlaylistCount")
    ]
    primary_disc_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="PrimaryDiscID"), pydantic.Field(alias="PrimaryDiscID")
    ]
    primary_report_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="PrimaryReportID"), pydantic.Field(alias="PrimaryReportID")
    ]
    summary: typing_extensions.Annotated[str, FieldMetadata(alias="Summary"), pydantic.Field(alias="Summary")]
    type: typing_extensions.Annotated[str, FieldMetadata(alias="Type"), pydantic.Field(alias="Type")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
