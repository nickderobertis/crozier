

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_internal_source_summary_proto import GeostoreInternalSourceSummaryProto


class GeostoreInternalFieldMetadataProto(UniversalBaseModel):
    is_auto: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isAuto"),
        pydantic.Field(
            alias="isAuto",
            description="Whether or not the piece of data has been generated automatically (i.e., by a bot/automated process based on heuristics/algorithms rather than coming as a fact set by some human user or data provider based on their knowledge). Note that this does NOT imply that the value was set as a result of a bot operation on the repository, since it is conceivable to use a bot/automated process simply as a way of convenience to ingest large amount of canonical/ground truth data.",
        ),
    ] = None
    """
    Whether or not the piece of data has been generated automatically (i.e., by a bot/automated process based on heuristics/algorithms rather than coming as a fact set by some human user or data provider based on their knowledge). Note that this does NOT imply that the value was set as a result of a bot operation on the repository, since it is conceivable to use a bot/automated process simply as a way of convenience to ingest large amount of canonical/ground truth data.
    """

    source_summary: typing_extensions.Annotated[
        typing.Optional[GeostoreInternalSourceSummaryProto],
        FieldMetadata(alias="sourceSummary"),
        pydantic.Field(
            alias="sourceSummary",
            description="Information about the source providing the piece of data this metadata is attached to.",
        ),
    ] = None
    """
    Information about the source providing the piece of data this metadata is attached to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
