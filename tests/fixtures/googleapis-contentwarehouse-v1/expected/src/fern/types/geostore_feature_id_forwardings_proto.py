

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_list_proto import GeostoreFeatureIdListProto
from .geostore_feature_id_proto import GeostoreFeatureIdProto


class GeostoreFeatureIdForwardingsProto(UniversalBaseModel):
    """
    Feature ID forwardings. There are many different types of ID forwardings, some of which are attached to live features, others to removed features. This information is available in multiple forms (with different completeness guarantees): (1) in RPC responses to read requests to the live Geo repository; (2) on disk, as part of the metadata section of features found in the (inactive) features snapshots; (3) on disk, as part of a separate feature_id_forwardings side table.
    """

    duplicate_of: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="duplicateOf"),
        pydantic.Field(
            alias="duplicateOf",
            description="If the feature has been marked as a DUPLICATE of another feature, this is the feature ID of that other feature. Note that the other feature may itself be removed. This field is always set.",
        ),
    ] = None
    """
    If the feature has been marked as a DUPLICATE of another feature, this is the feature ID of that other feature. Note that the other feature may itself be removed. This field is always set.
    """

    forwarded_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="forwardedId"),
        pydantic.Field(
            alias="forwardedId",
            description="The feature ID of the forwarded feature. This field is only set in case (3).",
        ),
    ] = None
    """
    The feature ID of the forwarded feature. This field is only set in case (3).
    """

    inactive_duplicate: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFeatureIdProto]],
        FieldMetadata(alias="inactiveDuplicate"),
        pydantic.Field(
            alias="inactiveDuplicate",
            description="If other features have been marked as DUPLICATE of this feature, this is the set of all such feature IDs. All feature IDs in this set should be for removed (aka inactive) features. Note that in the context of historical read requests against MapFacts (when ReadRequest.version_selection.timestamp is set), this field won't be set.",
        ),
    ] = None
    """
    If other features have been marked as DUPLICATE of this feature, this is the set of all such feature IDs. All feature IDs in this set should be for removed (aka inactive) features. Note that in the context of historical read requests against MapFacts (when ReadRequest.version_selection.timestamp is set), this field won't be set.
    """

    replaced_by: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdListProto],
        FieldMetadata(alias="replacedBy"),
        pydantic.Field(
            alias="replacedBy",
            description="DEPRECATED - Use feature.metadata.feature_replacement_info instead. This field was never populated.",
        ),
    ] = None
    """
    DEPRECATED - Use feature.metadata.feature_replacement_info instead. This field was never populated.
    """

    transitively_duplicate_of: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="transitivelyDuplicateOf"),
        pydantic.Field(
            alias="transitivelyDuplicateOf",
            description="If the feature has been transitively marked as a DUPLICATE of another feature (via a chain of size >= 1), this is the feature ID of that other feature which is the end of the chain. The field is always set even if the chain is of size 1. Note that the other feature may itself be removed. This field is only set in case (3).",
        ),
    ] = None
    """
    If the feature has been transitively marked as a DUPLICATE of another feature (via a chain of size >= 1), this is the feature ID of that other feature which is the end of the chain. The field is always set even if the chain is of size 1. Note that the other feature may itself be removed. This field is only set in case (3).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
