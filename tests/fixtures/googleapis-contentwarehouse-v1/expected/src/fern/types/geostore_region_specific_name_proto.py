

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_name_proto import GeostoreNameProto


class GeostoreRegionSpecificNameProto(UniversalBaseModel):
    """
    This protocol buffer supports a name per region per language, allowing it to represent the name of a given feature in different regions and languages. For example, the Persian Gulf has different English names in UAE versus Lebanon.
    """

    displayable_as_alternative_name: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="displayableAsAlternativeName"),
        pydantic.Field(
            alias="displayableAsAlternativeName",
            description="If true, this region specific name should be appended, in parentheses, to the appropriate name from FeatureProto.name, for the default rest of world behavior.",
        ),
    ] = None
    """
    If true, this region specific name should be appended, in parentheses, to the appropriate name from FeatureProto.name, for the default rest of world behavior.
    """

    name: typing.Optional[GeostoreNameProto] = pydantic.Field(default=None)
    """
    Name to be used for this feature in a specific region and language.
    """

    region_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="regionCode"),
        pydantic.Field(alias="regionCode", description="Region code (or other identifier) for the region."),
    ] = None
    """
    Region code (or other identifier) for the region.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
