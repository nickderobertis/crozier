

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_field_metadata_proto import GeostoreFieldMetadataProto
from .geostore_name_proto import GeostoreNameProto
from .geostore_relation_proto_relation import GeostoreRelationProtoRelation
from .proto2bridge_message_set import Proto2BridgeMessageSet


class GeostoreRelationProto(UniversalBaseModel):
    """
    This message is embedded within a FeatureProto, and represents a geographic or logical relationship of that feature to some other feature. Note that some relation types are there purely for the purpose of grouping together other relation types. They are noted as ABSTRACT in comments. Other relation types are no longer supported / in use. They are noted as DEPRECATED in comments (and marked with the standard deprecated option, too). Other relation types are reserved for future use or just not intended for use at all, for various internal reasons. They are noted as RESERVED in comments. WARNING: Updates to this proto within a FeatureProto's related_feature field handled by standalone pipelines and are NOT atomic with regard to updates to the features being referenced; we do not guarantee that a given MapFacts snapshot will be consistent between this field and the related features.
    """

    metadata: typing.Optional[GeostoreFieldMetadataProto] = pydantic.Field(default=None)
    """
    Field-level metadata for this relation.
    """

    other_feature_country_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="otherFeatureCountryCode"),
        pydantic.Field(
            alias="otherFeatureCountryCode",
            description="If and only if the other feature is of TYPE_COUNTRY, the 2-letter country code. This is the FLAG_COUNTRY_CODE_2 name of the country component.",
        ),
    ] = None
    """
    If and only if the other feature is of TYPE_COUNTRY, the 2-letter country code. This is the FLAG_COUNTRY_CODE_2 name of the country component.
    """

    other_feature_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="otherFeatureId"),
        pydantic.Field(
            alias="otherFeatureId",
            description="The feature ID of the feature to which we're relating. WARNING: the related feature does not necessarily have a bound that encloses this feature, so in a bucketing MapReduce, you may not be able to follow all relationships. Relations that use strong references are annotated above but you can also refer to IsRelationStrong() in geostore/base/public/relation.h.",
        ),
    ] = None
    """
    The feature ID of the feature to which we're relating. WARNING: the related feature does not necessarily have a bound that encloses this feature, so in a bucketing MapReduce, you may not be able to follow all relationships. Relations that use strong references are annotated above but you can also refer to IsRelationStrong() in geostore/base/public/relation.h.
    """

    other_feature_name: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreNameProto]],
        FieldMetadata(alias="otherFeatureName"),
        pydantic.Field(alias="otherFeatureName", description="RESERVED"),
    ] = None
    """
    RESERVED
    """

    other_feature_territorial_administrator: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="otherFeatureTerritorialAdministrator"),
        pydantic.Field(
            alias="otherFeatureTerritorialAdministrator",
            description="If and only if the other feature is of TYPE_DISPUTED_AREA, the territorial administrator found in its GeopoliticalAttachmentProto.administered_by field, if any. Since this string is copied exactly, it may be a 2-letter country code or another type of descriptive string.",
        ),
    ] = None
    """
    If and only if the other feature is of TYPE_DISPUTED_AREA, the territorial administrator found in its GeopoliticalAttachmentProto.administered_by field, if any. Since this string is copied exactly, it may be a 2-letter country code or another type of descriptive string.
    """

    other_feature_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="otherFeatureType"),
        pydantic.Field(alias="otherFeatureType", description="The type of the feature to which we're relating."),
    ] = None
    """
    The type of the feature to which we're relating.
    """

    overlap_fraction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="overlapFraction"),
        pydantic.Field(
            alias="overlapFraction",
            description="** DEPRECATED ** If relation is exactly RELATION_OVERLAPS but not any of its subcategories, overlap_fraction contains an estimate of the fraction of the geometry of this feature that intersects with the other feature, ranging from 0.0 to 1.0. Note that this is a rough estimate based on cell coverings, and may not be very accurate. In particular, values of 0.0 and 1.0 are possible, even though in principle they should not be.",
        ),
    ] = None
    """
    ** DEPRECATED ** If relation is exactly RELATION_OVERLAPS but not any of its subcategories, overlap_fraction contains an estimate of the fraction of the geometry of this feature that intersects with the other feature, ranging from 0.0 to 1.0. Note that this is a rough estimate based on cell coverings, and may not be very accurate. In particular, values of 0.0 and 1.0 are possible, even though in principle they should not be.
    """

    relation: typing.Optional[GeostoreRelationProtoRelation] = pydantic.Field(default=None)
    """
    The relationship of the feature that contains this RelationProto to the feature other_feature_id. Note the relation_is_reversed field below. Some relations imply weak references, other strong ones. Strong references are annotated above but you can also refer to IsRelationStrong() in geostore/base/public/relation.h.
    """

    relation_is_reversed: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="relationIsReversed"),
        pydantic.Field(alias="relationIsReversed", description="RESERVED"),
    ] = None
    """
    RESERVED
    """

    temporary_data: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="temporaryData"),
        pydantic.Field(
            alias="temporaryData",
            description="A place for clients to attach arbitrary data to a relation. Never set in MapFacts.",
        ),
    ] = None
    """
    A place for clients to attach arbitrary data to a relation. Never set in MapFacts.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
