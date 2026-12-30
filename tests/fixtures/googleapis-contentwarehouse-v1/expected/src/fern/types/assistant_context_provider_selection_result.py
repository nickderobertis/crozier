

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_context_provider_selection_policy import AssistantContextProviderSelectionPolicy
from .assistant_context_provider_selection_result_bucketed_final_score import (
    AssistantContextProviderSelectionResultBucketedFinalScore,
)


class AssistantContextProviderSelectionResult(UniversalBaseModel):
    """
    Message that gets returned from the Provider Selection Library (PSL). It encodes the scores, applied policies, and pruning decisions for a given provider candidate.
    """

    bucketed_final_score: typing_extensions.Annotated[
        typing.Optional[AssistantContextProviderSelectionResultBucketedFinalScore],
        FieldMetadata(alias="bucketedFinalScore"),
        pydantic.Field(
            alias="bucketedFinalScore",
            description="Alternative bucketed score for use by downstream ranking providers. A raw numeric score is subject to semantic-drift, while a bucket is not.",
        ),
    ] = None
    """
    Alternative bucketed score for use by downstream ranking providers. A raw numeric score is subject to semantic-drift, while a bucket is not.
    """

    final_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="finalScore"),
        pydantic.Field(
            alias="finalScore",
            description="Final score in the range [0,1] that can be used for ranking providers. Incorporates both policy rules and quality considerations.",
        ),
    ] = None
    """
    Final score in the range [0,1] that can be used for ranking providers. Incorporates both policy rules and quality considerations.
    """

    policy_applied: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantContextProviderSelectionPolicy]],
        FieldMetadata(alias="policyApplied"),
        pydantic.Field(alias="policyApplied", description="List of business policies applied to the candidate."),
    ] = None
    """
    List of business policies applied to the candidate.
    """

    should_prune: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="shouldPrune"),
        pydantic.Field(alias="shouldPrune", description="Indicates whether the candidate should be pruned."),
    ] = None
    """
    Indicates whether the candidate should be pruned.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
