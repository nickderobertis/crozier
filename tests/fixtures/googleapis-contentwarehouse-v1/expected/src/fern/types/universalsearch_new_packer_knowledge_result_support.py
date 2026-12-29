

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .universalsearch_new_packer_knowledge_result_support_provenance import (
    UniversalsearchNewPackerKnowledgeResultSupportProvenance,
)
from .universalsearch_new_packer_knowledge_result_support_source import (
    UniversalsearchNewPackerKnowledgeResultSupportSource,
)


class UniversalsearchNewPackerKnowledgeResultSupport(UniversalBaseModel):
    """
    Information about the result support for a given interpretation.
    """

    debug: typing.Optional[str] = pydantic.Field(default=None)
    """
    A debug message that summarizes how the score was computed. Populated if result was matched and in debug mode.
    """

    docid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The docid of the result, if available.
    """

    estimated_naviness: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="estimatedNaviness"),
        pydantic.Field(
            alias="estimatedNaviness",
            description="The naviness for this result. Each matcher can determine the naviness to use for the result. This can be copied directly from the result, or estimated based on clicks or some other heuristic. The value should be between 0 and 1 and should indicate the probability that the user will click on that result. The estimated_naviness is used to break ties when between results with the same rank.",
        ),
    ] = None
    """
    The naviness for this result. Each matcher can determine the naviness to use for the result. This can be copied directly from the result, or estimated based on clicks or some other heuristic. The value should be between 0 and 1 and should indicate the probability that the user will click on that result. The estimated_naviness is used to break ties when between results with the same rank.
    """

    provenance: typing.Optional[typing.List[UniversalsearchNewPackerKnowledgeResultSupportProvenance]] = pydantic.Field(
        default=None
    )
    """
    All provenances of this result support.
    """

    rank: typing.Optional[int] = pydantic.Field(default=None)
    """
    The 0 based rank for this result. When the source is MAIN_GSR this corresponds to the index of the result in the generic search response specific in AddKnowledgePackerPreprocessors. Otherwise, the rank should be estimated so the result is closest in importance to the web result at the same rank.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    A score from 0 to 1 inclusive that represents the strength of the result support. A score of one indicates this result is entirely about this interpretation.
    """

    source: typing.Optional[UniversalsearchNewPackerKnowledgeResultSupportSource] = pydantic.Field(default=None)
    """
    The source of the result support.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The result url when available.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
