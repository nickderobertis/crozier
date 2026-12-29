

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MissionFeed(UniversalBaseModel):
    data_feed_uid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dataFeedUid"), pydantic.Field(alias="dataFeedUid")
    ] = None
    filter_polygon: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="filterPolygon"), pydantic.Field(alias="filterPolygon")
    ] = None
    filter_cot_types_serialized: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="filterCotTypesSerialized"),
        pydantic.Field(alias="filterCotTypesSerialized"),
    ] = None
    filter_callsign: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="filterCallsign"), pydantic.Field(alias="filterCallsign")
    ] = None
    uid: typing.Optional[str] = None
    name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
