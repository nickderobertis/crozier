

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_nsr_nsr_chunks_with_source_info import QualityNsrNsrChunksWithSourceInfo


class QualityNsrNsrDataMetadata(UniversalBaseModel):
    """
    Contains meta information about this data. This field is only available in docjoins (and potentially MDU shards), it is not populated offline. NOTE: This is a new field (Nov 2022) and we do not want clients to depend on this; please contact qscore-team@ if you want to use this information.
    """

    encoded_lookup_information: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="encodedLookupInformation"),
        pydantic.Field(
            alias="encodedLookupInformation",
            description="Encoded lookup information. The fields set above are expensive to store. Storing them in docjoins is fine, but we cannot store them in MDU shards. In order for the MDU shards to display field provenance information, we store them as a bitfield. For details about the encoding and decoding scheme, see quality_nsr::util::EncodeMetadataLookupInformation. We expect this to occupy 8 bytes as long as there are less than 64 fields in NsrData proto, 12 bytes between 64 and 92 fields, etc.",
        ),
    ] = None
    """
    Encoded lookup information. The fields set above are expensive to store. Storing them in docjoins is fine, but we cannot store them in MDU shards. In order for the MDU shards to display field provenance information, we store them as a bitfield. For details about the encoding and decoding scheme, see quality_nsr::util::EncodeMetadataLookupInformation. We expect this to occupy 8 bytes as long as there are less than 64 fields in NsrData proto, 12 bytes between 64 and 92 fields, etc.
    """

    goldmine_lookup_key_per_field: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, int]],
        FieldMetadata(alias="goldmineLookupKeyPerField"),
        pydantic.Field(
            alias="goldmineLookupKeyPerField",
            description="Same as raffia_lookup_key_per_field. Note that the goldmine_lookups have priority; if a field appears in both goldmine and raffia entries, it means it was taken from goldmine. If it's missing here but present in raffia_lookup_key_per_field, it was taken from raffia.",
        ),
    ] = None
    """
    Same as raffia_lookup_key_per_field. Note that the goldmine_lookups have priority; if a field appears in both goldmine and raffia entries, it means it was taken from goldmine. If it's missing here but present in raffia_lookup_key_per_field, it was taken from raffia.
    """

    goldmine_lookup_keys: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="goldmineLookupKeys"),
        pydantic.Field(
            alias="goldmineLookupKeys",
            description="The lookup keys attempted by goldmine. Note that goldmine only runs for urls which can be chunked differently than raffia; in those cases, goldmine related fields are empty.",
        ),
    ] = None
    """
    The lookup keys attempted by goldmine. Note that goldmine only runs for urls which can be chunked differently than raffia; in those cases, goldmine related fields are empty.
    """

    last_time_processed_goldmine_in_seconds: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastTimeProcessedGoldmineInSeconds"),
        pydantic.Field(alias="lastTimeProcessedGoldmineInSeconds"),
    ] = None
    last_time_processed_mdu_in_seconds: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastTimeProcessedMduInSeconds"),
        pydantic.Field(
            alias="lastTimeProcessedMduInSeconds",
            description="This field is populated only during MDU population, so it's *not* present in docjoins, but it's present in production so that it can be displayed.",
        ),
    ] = None
    """
    This field is populated only during MDU population, so it's *not* present in docjoins, but it's present in production so that it can be displayed.
    """

    last_time_processed_raffia_in_seconds: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastTimeProcessedRaffiaInSeconds"),
        pydantic.Field(
            alias="lastTimeProcessedRaffiaInSeconds",
            description="Records the last time each system has processed the proto. These are recorded as seconds from the unix epoch. Ideally these fields would be google.protobuf.Timestamp, but the scoring bundle (which depends on this proto) does not understand proto3 syntax. See cl/500942047 for details.",
        ),
    ] = None
    """
    Records the last time each system has processed the proto. These are recorded as seconds from the unix epoch. Ideally these fields would be google.protobuf.Timestamp, but the scoring bundle (which depends on this proto) does not understand proto3 syntax. See cl/500942047 for details.
    """

    nsr_chunks_with_source_info: typing_extensions.Annotated[
        typing.Optional[QualityNsrNsrChunksWithSourceInfo],
        FieldMetadata(alias="nsrChunksWithSourceInfo"),
        pydantic.Field(
            alias="nsrChunksWithSourceInfo",
            description="Stores the NSRChunks (computed by goldmine) which were used to populate the data.",
        ),
    ] = None
    """
    Stores the NSRChunks (computed by goldmine) which were used to populate the data.
    """

    raffia_lookup_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="raffiaLookupKey"), pydantic.Field(alias="raffiaLookupKey")
    ] = None
    raffia_lookup_key_per_field: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, int]],
        FieldMetadata(alias="raffiaLookupKeyPerField"),
        pydantic.Field(
            alias="raffiaLookupKeyPerField",
            description="Returns the raffia lookup key per each field in the NsrData proto (with exclusion of the Metadata sub-message (i.e. this)). It contains information like 3 : 1, meaning that the field inside NsrData with id '3' (in this case 'host') has been taken by raffia from the raffia lookup key at index 1.",
        ),
    ] = None
    """
    Returns the raffia lookup key per each field in the NsrData proto (with exclusion of the Metadata sub-message (i.e. this)). It contains information like 3 : 1, meaning that the field inside NsrData with id '3' (in this case 'host') has been taken by raffia from the raffia lookup key at index 1.
    """

    raffia_lookup_keys: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="raffiaLookupKeys"),
        pydantic.Field(
            alias="raffiaLookupKeys",
            description="This is an internal field set by Raffia, to indicate which lookup keys have been attempted to populate the NsrData for this document. This will allow us to determine which key has been used to populate each field in the proto. The keys are ordered by lookup priority; raffia will give priority to earlier keys, and only take fields from later keys if they are missing.",
        ),
    ] = None
    """
    This is an internal field set by Raffia, to indicate which lookup keys have been attempted to populate the NsrData for this document. This will allow us to determine which key has been used to populate each field in the proto. The keys are ordered by lookup priority; raffia will give priority to earlier keys, and only take fields from later keys if they are missing.
    """

    raffia_signal_merger_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="raffiaSignalMergerUrl"),
        pydantic.Field(
            alias="raffiaSignalMergerUrl",
            description="The url used by NsrSignalMerger (http://google3/indexing/signals/signal-merger.h;l=1801;rcl=509297232) to select which NsrData value to keep. The SignalMerger merges all the NsrData coming from the dup url cluster, and select the NsrData value to return by choosing a single url in the cluster (see NsrSignalMerger class for details). NOTE: This field is populated only when there *is* a cluster. If there is no cluster, this is empty and the key used is the canonical (and only) url.",
        ),
    ] = None
    """
    The url used by NsrSignalMerger (http://google3/indexing/signals/signal-merger.h;l=1801;rcl=509297232) to select which NsrData value to keep. The SignalMerger merges all the NsrData coming from the dup url cluster, and select the NsrData value to return by choosing a single url in the cluster (see NsrSignalMerger class for details). NOTE: This field is populated only when there *is* a cluster. If there is no cluster, this is empty and the key used is the canonical (and only) url.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
