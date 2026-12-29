

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .local_date_time import LocalDateTime


class LockInfo(UniversalBaseModel):
    element_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="elementId"), pydantic.Field(alias="elementId")
    ] = None
    element_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="elementType"), pydantic.Field(alias="elementType")
    ] = None
    user: typing.Optional[str] = None
    creation_date: typing_extensions.Annotated[
        typing.Optional[LocalDateTime], FieldMetadata(alias="creationDate"), pydantic.Field(alias="creationDate")
    ] = None
    system_uuid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="systemUuid"), pydantic.Field(alias="systemUuid")
    ] = None
    station_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stationId"), pydantic.Field(alias="stationId")
    ] = None
    station_label: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stationLabel"), pydantic.Field(alias="stationLabel")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
