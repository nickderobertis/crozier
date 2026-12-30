

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .snapshot_snapshot_document import SnapshotSnapshotDocument


class SnapshotSnapshotMetadata(UniversalBaseModel):
    count_distinct_resources: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="countDistinctResources"),
        pydantic.Field(
            alias="countDistinctResources",
            description="The number of distinct resources fetched to render the content. This may aid the calculation of total page load time for user experience. For example, if total_content_length is only a few dozen kilobytes, but that is from fetching 100 distinct resources, total page load time might be much higher than the total_content_length would otherwise infer.",
        ),
    ] = None
    """
    The number of distinct resources fetched to render the content. This may aid the calculation of total page load time for user experience. For example, if total_content_length is only a few dozen kilobytes, but that is from fetching 100 distinct resources, total page load time might be much higher than the total_content_length would otherwise infer.
    """

    crawl_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="crawlTimestamp"),
        pydantic.Field(
            alias="crawlTimestamp",
            description="The time at which the main resource of the Snapshot was fetched, in seconds since epoch. Note that the various page dependencies may have been fetched at much earlier points in time (hours, maybe days) and that this could be off from the actual rendering time.",
        ),
    ] = None
    """
    The time at which the main resource of the Snapshot was fetched, in seconds since epoch. Note that the various page dependencies may have been fetched at much earlier points in time (hours, maybe days) and that this could be off from the actual rendering time.
    """

    snapshot_document: typing_extensions.Annotated[
        typing.Optional[SnapshotSnapshotDocument],
        FieldMetadata(alias="snapshotDocument"),
        pydantic.Field(alias="snapshotDocument"),
    ] = None
    snapshot_quality_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="snapshotQualityScore"),
        pydantic.Field(
            alias="snapshotQualityScore",
            description="The score here corresponds to the score in Snapshot, a number between 0.0 and 1.0 (higher the better).",
        ),
    ] = None
    """
    The score here corresponds to the score in Snapshot, a number between 0.0 and 1.0 (higher the better).
    """

    total_content_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="totalContentSize"),
        pydantic.Field(
            alias="totalContentSize",
            description="Number of bytes fetched to render the content. For example, to render a web page, this value would include the HTML, stylesheets, images, and all other dependencies. This can be used to calculate a coarse estimate of the total page load time a user might experience.",
        ),
    ] = None
    """
    Number of bytes fetched to render the content. For example, to render a web page, this value would include the HTML, stylesheets, images, and all other dependencies. This can be used to calculate a coarse estimate of the total page load time a user might experience.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
