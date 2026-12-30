

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_date_time_proto import GeostoreDateTimeProto
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_raw_data_proto import GeostoreRawDataProto
from .geostore_url_proto import GeostoreUrlProto
from .geostore_user_proto import GeostoreUserProto
from .proto2bridge_message_set import Proto2BridgeMessageSet


class GeostoreSourceInfoProto(UniversalBaseModel):
    """
    Source infos are the canonical way to establish data provenance. They can currently be set on features, edits, and issues. Every feature has a repeated list of SourceInfoProto messages to describe the source data that was used in building this feature. The data includes a feature id that points to additional data about the data source (version, copyright notice, etc), and optional "raw data" that is taken directly from the provider's format and has not been converted to a canonical form.
    """

    attribution_url: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreUrlProto]],
        FieldMetadata(alias="attributionUrl"),
        pydantic.Field(
            alias="attributionUrl",
            description="This is the URL of a page representing all the data from this source in this feature. It may have be the ultimate source of the data (in case of scraping) or merely the same data styled according the provider's taste. There is a similar field in DataSourceProto which is NOT cached in this field, since it has a different meaning.",
        ),
    ] = None
    """
    This is the URL of a page representing all the data from this source in this feature. It may have be the ultimate source of the data (in case of scraping) or merely the same data styled according the provider's taste. There is a similar field in DataSourceProto which is NOT cached in this field, since it has a different meaning.
    """

    collection_date: typing_extensions.Annotated[
        typing.Optional[GeostoreDateTimeProto],
        FieldMetadata(alias="collectionDate"),
        pydantic.Field(
            alias="collectionDate",
            description="The time that this particular piece of data was collected. If different attributes were collected on different dates, this is the date of the most recent edit.",
        ),
    ] = None
    """
    The time that this particular piece of data was collected. If different attributes were collected on different dates, this is the date of the most recent edit.
    """

    cookie: typing.Optional[str] = pydantic.Field(default=None)
    """
    A source info may have a magic cookie whose content and semantics are defined by the specific import process or third-party feed. For feeds that are processed by Distillery, the cookie, when set, should contain the unique identifier for the feature as provided by the feed.
    """

    dataset: typing.Optional[str] = pydantic.Field(default=None)
    """
    The dataset from which this SourceInfoProto was created. The content of this string will be determined by the data provider (e.g. for MultiNet data, "fra" would indicate the dataset for France). This field is unnecessary for providers that deliver a single dataset per release (e.g. Basarsoft).
    """

    gaia_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gaiaId"),
        pydantic.Field(
            alias="gaiaId",
            description='The Gaia ID of the user who provided us with this data. This field should never be set on source infos present on features, but may be set on source infos present on edits. DEPRECATED: Most clients should use the "user" field instead where Gaia IDs are encrypted.',
        ),
    ] = None
    """
    The Gaia ID of the user who provided us with this data. This field should never be set on source infos present on features, but may be set on source infos present on edits. DEPRECATED: Most clients should use the "user" field instead where Gaia IDs are encrypted.
    """

    impersonation_user: typing_extensions.Annotated[
        typing.Optional[GeostoreUserProto],
        FieldMetadata(alias="impersonationUser"),
        pydantic.Field(
            alias="impersonationUser",
            description="Information about an internal user or system that is operating on behalf of `user` by way of impersonation.",
        ),
    ] = None
    """
    Information about an internal user or system that is operating on behalf of `user` by way of impersonation.
    """

    layer: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the layer from which this SourceInfoProto was created.
    """

    ogr_fid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ogrFid"),
        pydantic.Field(
            alias="ogrFid",
            description="The OGR feature identifier from which this SourceInfoProto was created. This is an internal OGR record identifier and has nothing to do with any of the feature's fields or the FeatureIdProto for the FeatureProto containing this SourceInfoProto. This field is present only for debugging purposes and possible use in the match pattern of a FeatureChangeProto designed to fix bad source data very early in the importing process.",
        ),
    ] = None
    """
    The OGR feature identifier from which this SourceInfoProto was created. This is an internal OGR record identifier and has nothing to do with any of the feature's fields or the FeatureIdProto for the FeatureProto containing this SourceInfoProto. This field is present only for debugging purposes and possible use in the match pattern of a FeatureChangeProto designed to fix bad source data very early in the importing process.
    """

    provider: typing.Optional[int] = pydantic.Field(default=None)
    """
    The data provider from which this source info was generated. The value must be equal to the one on the TYPE_DATA_SOURCE feature referenced by this source info via the source_id reference (see above). 
    """

    raw_data: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreRawDataProto]],
        FieldMetadata(alias="rawData"),
        pydantic.Field(
            alias="rawData",
            description='A source info may optionally have a set of key-value pairs that provide "raw data" specific to that source. The types of raw data available will vary from one provider to another and should not be used in production code. Instead, new fields and/or protocol buffers should be defined to represent this information in a canonical form, and the relevant importers should be modified to populate these new fields.',
        ),
    ] = None
    """
    A source info may optionally have a set of key-value pairs that provide "raw data" specific to that source. The types of raw data available will vary from one provider to another and should not be used in production code. Instead, new fields and/or protocol buffers should be defined to represent this information in a canonical form, and the relevant importers should be modified to populate these new fields.
    """

    release: typing.Optional[str] = pydantic.Field(default=None)
    """
    The data release from which this SourceInfoProto was created. The format for this string is provider-dependent (e.g. a MultiNet release would look like "2008.01").
    """

    source_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="sourceId"),
        pydantic.Field(
            alias="sourceId",
            description="A source info may have a corresponding TYPE_DATA_SOURCE feature that describes it (provider, copyright information, date of release, etc). In the context of edits and issues, this field should not be set.",
        ),
    ] = None
    """
    A source info may have a corresponding TYPE_DATA_SOURCE feature that describes it (provider, copyright information, date of release, etc). In the context of edits and issues, this field should not be set.
    """

    temporary_data: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="temporaryData"),
        pydantic.Field(
            alias="temporaryData",
            description="A place for clients to attach arbitrary data to a source info. Never set in MapFacts.",
        ),
    ] = None
    """
    A place for clients to attach arbitrary data to a source info. Never set in MapFacts.
    """

    user: typing.Optional[GeostoreUserProto] = pydantic.Field(default=None)
    """
    RESERVED
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
