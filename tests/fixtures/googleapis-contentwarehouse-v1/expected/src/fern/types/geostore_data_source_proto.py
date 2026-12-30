

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_data_source_proto_provider import GeostoreDataSourceProtoProvider
from .geostore_date_time_proto import GeostoreDateTimeProto
from .geostore_raw_metadata_proto import GeostoreRawMetadataProto
from .geostore_url_proto import GeostoreUrlProto


class GeostoreDataSourceProto(UniversalBaseModel):
    """
    Every data source used to construct a data repository has an associated feature that provides more information about it. The standard feature properties have the following interpretations: bound - The bounds must includes all features that refer to this data source, so that bucketing MapReduce passes work correctly. name - The provider name associated with this data source. It is expected to remain constant from release to release, and between datasets. address - should be empty. point, polyline, polygon - should be empty. source_info - should not be set. child - should be empty.
    """

    attribution_url: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreUrlProto]],
        FieldMetadata(alias="attributionUrl"),
        pydantic.Field(
            alias="attributionUrl",
            description="This is the URL of a website representing this DataSource as a whole. If this DataSource feature is specific to a particular dataset or product, the page may contain information relevant to that dataset or product or may be the main page of the organization.",
        ),
    ] = None
    """
    This is the URL of a website representing this DataSource as a whole. If this DataSource feature is specific to a particular dataset or product, the page may contain information relevant to that dataset or product or may be the main page of the organization.
    """

    copyright_owner: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="copyrightOwner"),
        pydantic.Field(
            alias="copyrightOwner",
            description='A UTF8 string that will be inserted in copyright messages to refer to this copyright owner, e.g. "Tele Atlas".',
        ),
    ] = None
    """
    A UTF8 string that will be inserted in copyright messages to refer to this copyright owner, e.g. "Tele Atlas".
    """

    copyright_year: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="copyrightYear"),
        pydantic.Field(
            alias="copyrightYear",
            description="The copyright year of this data (which may be different than the year of the release date), e.g. 2005.",
        ),
    ] = None
    """
    The copyright year of this data (which may be different than the year of the release date), e.g. 2005.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A free-form description of this data source. Ideally the description should include: - Where the data was obtained (URL, company name, individual, etc). - Where to find detailed documentation. - A brief summary of the licensing terms. - As much internal and external contact information as possible (e.g. who to ask about licensing questions, interpreting the data, updating the data, fixing bugs in the importer, etc).
    """

    importer_build_info: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="importerBuildInfo"),
        pydantic.Field(
            alias="importerBuildInfo",
            description="The build information of the importer binary used to generate this data source.",
        ),
    ] = None
    """
    The build information of the importer binary used to generate this data source.
    """

    importer_build_target: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="importerBuildTarget"),
        pydantic.Field(
            alias="importerBuildTarget",
            description="The build target of the importer binary used to generate this data source.",
        ),
    ] = None
    """
    The build target of the importer binary used to generate this data source.
    """

    importer_client_info: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="importerClientInfo"),
        pydantic.Field(
            alias="importerClientInfo",
            description="The Perforce client information of the importer binary used to generate this data source.",
        ),
    ] = None
    """
    The Perforce client information of the importer binary used to generate this data source.
    """

    importer_mpm_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="importerMpmVersion"),
        pydantic.Field(
            alias="importerMpmVersion",
            description="If the importer was built as an MPM, the version number can be stored in this field. As with build_info, this can be useful when tracking down issues that may be due to the use of a particular binary.",
        ),
    ] = None
    """
    If the importer was built as an MPM, the version number can be stored in this field. As with build_info, this can be useful when tracking down issues that may be due to the use of a particular binary.
    """

    importer_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="importerTimestamp"),
        pydantic.Field(
            alias="importerTimestamp",
            description="The timestamp of the importer binary used to generate this data source.",
        ),
    ] = None
    """
    The timestamp of the importer binary used to generate this data source.
    """

    provider: typing.Optional[GeostoreDataSourceProtoProvider] = pydantic.Field(default=None)
    """
    The provider type of this data source.
    """

    raw_metadata: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreRawMetadataProto]],
        FieldMetadata(alias="rawMetadata"),
        pydantic.Field(
            alias="rawMetadata",
            description="For every key that is used in raw_data from this source, there must be a corresponding entry in raw_metadata that describes this key.",
        ),
    ] = None
    """
    For every key that is used in raw_data from this source, there must be a corresponding entry in raw_metadata that describes this key.
    """

    release: typing.Optional[str] = pydantic.Field(default=None)
    """
    A release string that doesn't have to be a date. This is provided so that we can preserve provider release strings that aren't based on dates. If you don't set it, the release_date will get formatted into this field for debugging purposes.
    """

    release_date: typing_extensions.Annotated[
        typing.Optional[GeostoreDateTimeProto],
        FieldMetadata(alias="releaseDate"),
        pydantic.Field(alias="releaseDate", description="The release date of this data."),
    ] = None
    """
    The release date of this data.
    """

    source_dataset: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceDataset"),
        pydantic.Field(
            alias="sourceDataset",
            description='A data provider defined string describing the source dataset from which the features of this data source were generated. For example, the MultiNet "fra" dataset produces features for both France and Monaco.',
        ),
    ] = None
    """
    A data provider defined string describing the source dataset from which the features of this data source were generated. For example, the MultiNet "fra" dataset produces features for both France and Monaco.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
