

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class RepositoryWebrefAnnotatorProfile(UniversalBaseModel):
    """
    A message to collect annotator performance data.
    """

    num_candidate_mentions: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numCandidateMentions"), pydantic.Field(alias="numCandidateMentions")
    ] = None
    num_entities: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numEntities"), pydantic.Field(alias="numEntities")
    ] = None
    num_mentions: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numMentions"), pydantic.Field(alias="numMentions")
    ] = None
    num_tokens: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numTokens"), pydantic.Field(alias="numTokens")
    ] = None
    processor_timings_root: typing_extensions.Annotated[
        typing.Optional["RepositoryWebrefProcessorTiming"],
        FieldMetadata(alias="processorTimingsRoot"),
        pydantic.Field(
            alias="processorTimingsRoot",
            description="Root/total of the timings from all the processors that worked on the given document or query.",
        ),
    ] = None
    """
    Root/total of the timings from all the processors that worked on the given document or query.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .repository_webref_processor_timing import RepositoryWebrefProcessorTiming

update_forward_refs(RepositoryWebrefAnnotatorProfile, RepositoryWebrefProcessorTiming=RepositoryWebrefProcessorTiming)
