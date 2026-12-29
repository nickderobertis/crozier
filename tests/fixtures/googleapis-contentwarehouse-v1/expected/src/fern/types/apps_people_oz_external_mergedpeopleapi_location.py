

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_location_source import AppsPeopleOzExternalMergedpeopleapiLocationSource
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)


class AppsPeopleOzExternalMergedpeopleapiLocation(UniversalBaseModel):
    building_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="buildingId"), pydantic.Field(alias="buildingId")
    ] = None
    building_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="buildingName"),
        pydantic.Field(
            alias="buildingName",
            description="The building_name field is only filled if the DESK_LOCATION_ADDITIONAL_DATA extension is active.",
        ),
    ] = None
    """
    The building_name field is only filled if the DESK_LOCATION_ADDITIONAL_DATA extension is active.
    """

    current: typing.Optional[bool] = None
    desk_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deskCode"),
        pydantic.Field(alias="deskCode", description="Most specific textual description of individual desk location."),
    ] = None
    """
    Most specific textual description of individual desk location.
    """

    floor_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="floorName"), pydantic.Field(alias="floorName")
    ] = None
    floor_section: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="floorSection"), pydantic.Field(alias="floorSection")
    ] = None
    last_update_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastUpdateTime"),
        pydantic.Field(
            alias="lastUpdateTime", description="Indicates the time this location was added or last edited."
        ),
    ] = None
    """
    Indicates the time this location was added or last edited.
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    source: typing.Optional[AppsPeopleOzExternalMergedpeopleapiLocationSource] = pydantic.Field(default=None)
    """
    Value indicates the origin of this location information.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Describes the type of location. For e.g. Grew_up, Desk. Corresponds to FBS backend.proto Location.StandardTag
    """

    value: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
