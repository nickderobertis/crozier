

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_property_id_proto import GeostoreFeaturePropertyIdProto
from .geostore_field_with_rights_proto_min_rights_level import GeostoreFieldWithRightsProtoMinRightsLevel


class GeostoreFieldWithRightsProto(UniversalBaseModel):
    """
    Proto used to represent rights for a feature property id. See go/geo-rights for more details. NOTE: Use google3/geostore/provenance/public/rights.h or google3/java/com/google/geostore/provenance/rights/Rights.java instead of accessing this proto directly.
    """

    attribute_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="attributeId"),
        pydantic.Field(alias="attributeId", description="**DEPRECATED** Never set. "),
    ] = None
    """
    **DEPRECATED** Never set. 
    """

    feature_property_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeaturePropertyIdProto],
        FieldMetadata(alias="featurePropertyId"),
        pydantic.Field(
            alias="featurePropertyId", description="The feature property id for which this entry tracks rights."
        ),
    ] = None
    """
    The feature property id for which this entry tracks rights.
    """

    field_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="fieldType"),
        pydantic.Field(
            alias="fieldType",
            description="**DEPRECATED** The field type for which this entry tracks rights. There may be multiple entries for the same field type - prefer feature_property_id to uniquely identify a particular entry. ",
        ),
    ] = None
    """
    **DEPRECATED** The field type for which this entry tracks rights. There may be multiple entries for the same field type - prefer feature_property_id to uniquely identify a particular entry. 
    """

    min_rights_level: typing_extensions.Annotated[
        typing.Optional[GeostoreFieldWithRightsProtoMinRightsLevel],
        FieldMetadata(alias="minRightsLevel"),
        pydantic.Field(
            alias="minRightsLevel",
            description="The minimum rights level among all current values for this feature property id.",
        ),
    ] = None
    """
    The minimum rights level among all current values for this feature property id.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
