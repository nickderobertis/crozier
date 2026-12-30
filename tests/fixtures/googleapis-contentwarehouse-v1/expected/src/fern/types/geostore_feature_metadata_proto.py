

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_field_metadata_proto import GeostoreFeatureFieldMetadataProto
from .geostore_feature_history_metadata_proto import GeostoreFeatureHistoryMetadataProto
from .geostore_feature_id_forwardings_proto import GeostoreFeatureIdForwardingsProto
from .geostore_feature_metadata_proto_bulk_updatable import GeostoreFeatureMetadataProtoBulkUpdatable
from .geostore_feature_replacement_info_proto import GeostoreFeatureReplacementInfoProto


class GeostoreFeatureMetadataProto(UniversalBaseModel):
    """
    General metadata related to a given feature in the Geo repository.
    """

    bulk_updatable: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureMetadataProtoBulkUpdatable],
        FieldMetadata(alias="bulkUpdatable"),
        pydantic.Field(
            alias="bulkUpdatable",
            description="This field indicates whether the feature is subject to bulk updates. Caution must be exercised while editing such features since the changes made by the edits will be overwritten by the bulk update (if the feature is bulk updated). See go/mapfacts-abu for more information.",
        ),
    ] = None
    """
    This field indicates whether the feature is subject to bulk updates. Caution must be exercised while editing such features since the changes made by the edits will be overwritten by the bulk update (if the feature is bulk updated). See go/mapfacts-abu for more information.
    """

    core_version_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="coreVersionToken"),
        pydantic.Field(
            alias="coreVersionToken",
            description="core_version_token is an opaque token representing the version of the core fields of the feature. This field is not updated when attachments are changed.",
        ),
    ] = None
    """
    core_version_token is an opaque token representing the version of the core fields of the feature. This field is not updated when attachments are changed.
    """

    feature_replacement_info: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureReplacementInfoProto],
        FieldMetadata(alias="featureReplacementInfo"),
        pydantic.Field(
            alias="featureReplacementInfo",
            description="Metadata for tracking when a feature is derived from or replaced by another feature or set of features.",
        ),
    ] = None
    """
    Metadata for tracking when a feature is derived from or replaced by another feature or set of features.
    """

    field_metadata: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureFieldMetadataProto],
        FieldMetadata(alias="fieldMetadata"),
        pydantic.Field(
            alias="fieldMetadata",
            description="Metadata about certain repeated fields and their subfields, for which field type is not granular enough.",
        ),
    ] = None
    """
    Metadata about certain repeated fields and their subfields, for which field type is not granular enough.
    """

    forwardings: typing.Optional[GeostoreFeatureIdForwardingsProto] = pydantic.Field(default=None)
    """
    Feature ID forwardings, if applicable.
    """

    history: typing.Optional[GeostoreFeatureHistoryMetadataProto] = pydantic.Field(default=None)
    """
    Metadata related to the history.
    """

    version_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="versionToken"),
        pydantic.Field(
            alias="versionToken",
            description="version_token is an opaque token representing the version of this feature. It can be used as a concurrency token when sending edits.",
        ),
    ] = None
    """
    version_token is an opaque token representing the version of this feature. It can be used as a concurrency token when sending edits.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
