

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MapLayer(UniversalBaseModel):
    min_zoom: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="minZoom"), pydantic.Field(alias="minZoom")
    ] = None
    max_zoom: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxZoom"), pydantic.Field(alias="maxZoom")
    ] = None
    north: typing.Optional[float] = None
    south: typing.Optional[float] = None
    east: typing.Optional[float] = None
    west: typing.Optional[float] = None
    uid: typing.Optional[str] = None
    creator_uid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="creatorUid"), pydantic.Field(alias="creatorUid")
    ] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    type: typing.Optional[str] = None
    url: typing.Optional[str] = None
    tile_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tileType"), pydantic.Field(alias="tileType")
    ] = None
    server_parts: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="serverParts"), pydantic.Field(alias="serverParts")
    ] = None
    background_color: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="backgroundColor"), pydantic.Field(alias="backgroundColor")
    ] = None
    tile_update: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tileUpdate"), pydantic.Field(alias="tileUpdate")
    ] = None
    additional_parameters: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="additionalParameters"), pydantic.Field(alias="additionalParameters")
    ] = None
    coordinate_system: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="coordinateSystem"), pydantic.Field(alias="coordinateSystem")
    ] = None
    version: typing.Optional[str] = None
    layers: typing.Optional[str] = None
    path: typing.Optional[str] = None
    after: typing.Optional[str] = None
    opacity: typing.Optional[int] = None
    create_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createTime"), pydantic.Field(alias="createTime")
    ] = None
    modified_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="modifiedTime"), pydantic.Field(alias="modifiedTime")
    ] = None
    default_layer: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="defaultLayer"), pydantic.Field(alias="defaultLayer")
    ] = None
    enabled: typing.Optional[bool] = None
    ignore_errors: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="ignoreErrors"), pydantic.Field(alias="ignoreErrors")
    ] = None
    invert_y_coordinate: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="invertYCoordinate"), pydantic.Field(alias="invertYCoordinate")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
