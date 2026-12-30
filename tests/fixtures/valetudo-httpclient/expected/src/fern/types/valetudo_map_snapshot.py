

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .valetudo_map_snapshot_map import ValetudoMapSnapshotMap


class ValetudoMapSnapshot(UniversalBaseModel):
    id: typing.Optional[str] = None
    timestamp: typing.Optional[str] = pydantic.Field(default=None)
    """
    Datetime in ISO8601 format
    """

    map_: typing_extensions.Annotated[
        typing.Optional[ValetudoMapSnapshotMap], FieldMetadata(alias="map"), pydantic.Field(alias="map")
    ] = None
    meta_data: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]], FieldMetadata(alias="metaData"), pydantic.Field(alias="metaData")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
