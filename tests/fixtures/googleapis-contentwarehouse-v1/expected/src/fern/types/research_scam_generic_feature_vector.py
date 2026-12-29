

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .research_scam_generic_feature_vector_crowding import ResearchScamGenericFeatureVectorCrowding
from .research_scam_generic_feature_vector_feature_type import ResearchScamGenericFeatureVectorFeatureType
from .research_scam_generic_feature_vector_fixed_point_metadata import (
    ResearchScamGenericFeatureVectorFixedPointMetadata,
)
from .research_scam_generic_feature_vector_norm_type import ResearchScamGenericFeatureVectorNormType
from .research_scam_generic_feature_vector_restrict_tokens import ResearchScamGenericFeatureVectorRestrictTokens
from .research_scam_query_metadata import ResearchScamQueryMetadata


class ResearchScamGenericFeatureVector(UniversalBaseModel):
    """
    ===================================================================== # GenericFeatureVector Last tag used: 23
    """

    class_label: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="classLabel"),
        pydantic.Field(
            alias="classLabel",
            description="The class label of this datapoint. This should be populated if ScaM is being used for nearest-neighbor-based classification.",
        ),
    ] = None
    """
    The class label of this datapoint. This should be populated if ScaM is being used for nearest-neighbor-based classification.
    """

    crowding: typing.Optional[ResearchScamGenericFeatureVectorCrowding] = None
    data_id_str: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dataIdStr"),
        pydantic.Field(
            alias="dataIdStr",
            description="Optional point id that can contain an arbitrary (unrestricted in content) value except when the data is provided via SSTable (sharded or not). In the case of SSTable the data_id_str must be set for _all_ points in all shards or the SSTable keys will be used as the values for the data_id_str of the respective points. In either SSTable case--data_id_str provided explicitly or via the key--the values must be unique across all shards.",
        ),
    ] = None
    """
    Optional point id that can contain an arbitrary (unrestricted in content) value except when the data is provided via SSTable (sharded or not). In the case of SSTable the data_id_str must be set for _all_ points in all shards or the SSTable keys will be used as the values for the data_id_str of the respective points. In either SSTable case--data_id_str provided explicitly or via the key--the values must be unique across all shards.
    """

    expiration_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="expirationTimestamp"),
        pydantic.Field(
            alias="expirationTimestamp",
            description="A timestamp after which this datapoint is considered no longer valid and is eligible for deletion. The exact meaning varies with application/configuration.",
        ),
    ] = None
    """
    A timestamp after which this datapoint is considered no longer valid and is eligible for deletion. The exact meaning varies with application/configuration.
    """

    feature_dim: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="featureDim"),
        pydantic.Field(
            alias="featureDim",
            description="DEPRECATED: - this field can safely be left unspecified. For dense vectors, dimensionality is inferred from the number of values specified, and must be identical to this, or unspecified. For sparse vectors, the default value is correct for most users, and allows use of 64-bit hash values for feature indices.",
        ),
    ] = None
    """
    DEPRECATED: - this field can safely be left unspecified. For dense vectors, dimensionality is inferred from the number of values specified, and must be identical to this, or unspecified. For sparse vectors, the default value is correct for most users, and allows use of 64-bit hash values for feature indices.
    """

    feature_index: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="featureIndex"),
        pydantic.Field(
            alias="featureIndex",
            description=" - for SPARSE vectors, specifies indices of the nonzero dimensions whose values are specified by the , , or field. This field is not used when specifying dense vectors.",
        ),
    ] = None
    """
     - for SPARSE vectors, specifies indices of the nonzero dimensions whose values are specified by the , , or field. This field is not used when specifying dense vectors.
    """

    feature_type: typing_extensions.Annotated[
        typing.Optional[ResearchScamGenericFeatureVectorFeatureType],
        FieldMetadata(alias="featureType"),
        pydantic.Field(alias="featureType", description="Describes the type of feature values."),
    ] = None
    """
    Describes the type of feature values.
    """

    feature_value_double: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="featureValueDouble"),
        pydantic.Field(alias="featureValueDouble"),
    ] = None
    feature_value_float: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="featureValueFloat"),
        pydantic.Field(
            alias="featureValueFloat",
            description="Actual feature vector. Only one of the following should be populated. This list has to be kept in sync with FeatureType enum. NOTES: Binary features are stored as ones or zeroes in feature_value_int64. Floating point values (feature_value_float, feature_value_double) may not be NaN.",
        ),
    ] = None
    """
    Actual feature vector. Only one of the following should be populated. This list has to be kept in sync with FeatureType enum. NOTES: Binary features are stored as ones or zeroes in feature_value_int64. Floating point values (feature_value_float, feature_value_double) may not be NaN.
    """

    feature_value_int64: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="featureValueInt64"),
        pydantic.Field(alias="featureValueInt64"),
    ] = None
    feature_value_string: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="featureValueString"), pydantic.Field(alias="featureValueString")
    ] = None
    fixed_point_metadata: typing_extensions.Annotated[
        typing.Optional[ResearchScamGenericFeatureVectorFixedPointMetadata],
        FieldMetadata(alias="fixedPointMetadata"),
        pydantic.Field(alias="fixedPointMetadata"),
    ] = None
    internal_only_is_secondary_partition: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="internalOnlyIsSecondaryPartition"),
        pydantic.Field(
            alias="internalOnlyIsSecondaryPartition",
            description="copybara:strip_begin INTERNAL USE ONLY! The ScaM Team reserves the right to remove this field and reuse its proto tag without notice. DO NOT USE outside of build_shards_pipeline! This field is used inside build_shards_pipeline to indicate whether this GFV is residing in its secondary (vs. primary) partition. copybara:strip_end",
        ),
    ] = None
    """
    copybara:strip_begin INTERNAL USE ONLY! The ScaM Team reserves the right to remove this field and reuse its proto tag without notice. DO NOT USE outside of build_shards_pipeline! This field is used inside build_shards_pipeline to indicate whether this GFV is residing in its secondary (vs. primary) partition. copybara:strip_end
    """

    norm_type: typing_extensions.Annotated[
        typing.Optional[ResearchScamGenericFeatureVectorNormType],
        FieldMetadata(alias="normType"),
        pydantic.Field(alias="normType", description="Describes if data has been normalized and the type."),
    ] = None
    """
    Describes if data has been normalized and the type.
    """

    query_metadata: typing_extensions.Annotated[
        typing.Optional[ResearchScamQueryMetadata],
        FieldMetadata(alias="queryMetadata"),
        pydantic.Field(
            alias="queryMetadata",
            description="copybara:strip_begin A field that contains metadata information when the datapoint is acting as a query. copybara:strip_end",
        ),
    ] = None
    """
    copybara:strip_begin A field that contains metadata information when the datapoint is acting as a query. copybara:strip_end
    """

    restrict_tokens: typing_extensions.Annotated[
        typing.Optional[ResearchScamGenericFeatureVectorRestrictTokens],
        FieldMetadata(alias="restrictTokens"),
        pydantic.Field(alias="restrictTokens", description="copybara:strip_end_and_replace reserved 15;"),
    ] = None
    """
    copybara:strip_end_and_replace reserved 15;
    """

    tokens: typing.Optional[typing.List[int]] = None
    userinfo: typing.Optional[str] = pydantic.Field(default=None)
    """
    This field allows application-specific metadata to be stored in a GFV. This information may be used by custom binaries or in pre- or postprocessing outside of ScaM. Use cases include but are not limited to: * Dataset IDs, if multiple datasets are multiplexed into one physical file or network location. * An alternative, possibly more human-readable representation of the data represented by this GFV, for e.g. debugging purposes. * Outputting the contents of this field verbatim to the metadata field of the NearestNeighbors.Neighbor proto.
    """

    weight: typing.Optional[float] = pydantic.Field(default=None)
    """
    DEPRECATED fields. Ignored by ScaM binaries. Do not use.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
