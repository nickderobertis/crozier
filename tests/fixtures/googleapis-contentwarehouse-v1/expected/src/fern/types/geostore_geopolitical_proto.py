

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_region_specific_name_proto import GeostoreRegionSpecificNameProto


class GeostoreGeopoliticalProto(UniversalBaseModel):
    conveys_attribution_to: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="conveysAttributionTo"),
        pydantic.Field(
            alias="conveysAttributionTo",
            description='If present, some aspect of this feature (usually name or geometry) can signify ownership of the area by the region specified. The string, if present, will be a region code. E.g., suppose a TYPE_POSTAL_CODE feature has a Russian format in Crimea (which is disputed by Ukraine), then this field would be set to "RU".',
        ),
    ] = None
    """
    If present, some aspect of this feature (usually name or geometry) can signify ownership of the area by the region specified. The string, if present, will be a region code. E.g., suppose a TYPE_POSTAL_CODE feature has a Russian format in Crimea (which is disputed by Ukraine), then this field would be set to "RU".
    """

    region_specific_name: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreRegionSpecificNameProto]],
        FieldMetadata(alias="regionSpecificName"),
        pydantic.Field(
            alias="regionSpecificName",
            description="Any specific handling of this feature's name from different regions' POVs.",
        ),
    ] = None
    """
    Any specific handling of this feature's name from different regions' POVs.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
