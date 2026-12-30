

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_building_proto_structure import GeostoreBuildingProtoStructure
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_field_metadata_proto import GeostoreFieldMetadataProto


class GeostoreBuildingProto(UniversalBaseModel):
    """
    This protocol buffer holds the building-specific attributes for features of type TYPE_COMPOUND_BUILDING.
    """

    base_height_meters_agl: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="baseHeightMetersAgl"),
        pydantic.Field(
            alias="baseHeightMetersAgl",
            description="The height of the base of this building, in meters above ground-level, if known.",
        ),
    ] = None
    """
    The height of the base of this building, in meters above ground-level, if known.
    """

    default_display_level: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="defaultDisplayLevel"),
        pydantic.Field(
            alias="defaultDisplayLevel",
            description="The level in this building that should get displayed by default. If present, the default display level must be one of this building's levels that are listed in the level[] field, and if a level is set as a default level of one building, all buildings sharing the level should have that same level as their default level. If not present, clients should not display any level by default for that building.",
        ),
    ] = None
    """
    The level in this building that should get displayed by default. If present, the default display level must be one of this building's levels that are listed in the level[] field, and if a level is set as a default level of one building, all buildings sharing the level should have that same level as their default level. If not present, clients should not display any level by default for that building.
    """

    floors: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of floors above the base of the building, if known. For example a regular 1-story building would set this to "1". Use a value of GeostoreConstants::kDefaultHeightPerFloor when converting "floors" to "height_meters".
    """

    floors_metadata: typing_extensions.Annotated[
        typing.Optional[GeostoreFieldMetadataProto],
        FieldMetadata(alias="floorsMetadata"),
        pydantic.Field(alias="floorsMetadata"),
    ] = None
    height_meters: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="heightMeters"),
        pydantic.Field(
            alias="heightMeters", description="The height of the building above its base, in meters, if known."
        ),
    ] = None
    """
    The height of the building above its base, in meters, if known.
    """

    height_meters_metadata: typing_extensions.Annotated[
        typing.Optional[GeostoreFieldMetadataProto],
        FieldMetadata(alias="heightMetersMetadata"),
        pydantic.Field(alias="heightMetersMetadata"),
    ] = None
    level: typing.Optional[typing.List[GeostoreFeatureIdProto]] = pydantic.Field(default=None)
    """
    The levels in this building, in no particular order. These levels refer back to the building via another strong reference (the LevelProto.building field).
    """

    structure: typing.Optional[GeostoreBuildingProtoStructure] = pydantic.Field(default=None)
    """
    "Structure" denotes a physical architecture of the building that is readily visible. This attribute is useful in that rarer structures can make good landmarks.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
