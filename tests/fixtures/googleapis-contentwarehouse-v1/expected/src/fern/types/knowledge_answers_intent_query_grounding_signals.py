

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_grounding_signals_pgrp_output_format import (
    KnowledgeAnswersIntentQueryGroundingSignalsPgrpOutputFormat,
)
from .knowledge_answers_intent_query_grounding_signals_provenance import (
    KnowledgeAnswersIntentQueryGroundingSignalsProvenance,
)
from .knowledge_answers_intent_query_grounding_signals_sentiment import (
    KnowledgeAnswersIntentQueryGroundingSignalsSentiment,
)


class KnowledgeAnswersIntentQueryGroundingSignals(UniversalBaseModel):
    """
    Grounding-related signals to be propagated down stream. Next ID: 14
    """

    added_by_grounding: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="addedByGrounding"), pydantic.Field(alias="addedByGrounding")
    ] = None
    groundability_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="groundabilityScore"),
        pydantic.Field(
            alias="groundabilityScore",
            description="Score indicating how grounded the intent is, populated by the Grounding Box, used by the pre-fulfillment ranker, see http://go/prefulfillment-ranker.",
        ),
    ] = None
    """
    Score indicating how grounded the intent is, populated by the Grounding Box, used by the pre-fulfillment ranker, see http://go/prefulfillment-ranker.
    """

    num_constraints: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numConstraints"),
        pydantic.Field(
            alias="numConstraints",
            description="Sum of the number of constraints used by the Grounding Box to ground each variable.",
        ),
    ] = None
    """
    Sum of the number of constraints used by the Grounding Box to ground each variable.
    """

    num_constraints_satisfied: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numConstraintsSatisfied"),
        pydantic.Field(
            alias="numConstraintsSatisfied",
            description="Sum of the number of constraints satisfied for each variable. Depending on the match score for a constraint, this number can be fractional and is in the range [0, num_constraints].",
        ),
    ] = None
    """
    Sum of the number of constraints satisfied for each variable. Depending on the match score for a constraint, this number can be fractional and is in the range [0, num_constraints].
    """

    num_groundable_args: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numGroundableArgs"),
        pydantic.Field(alias="numGroundableArgs", description="Number of groundable arguments in the parsed intent."),
    ] = None
    """
    Number of groundable arguments in the parsed intent.
    """

    num_grounded_args: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numGroundedArgs"),
        pydantic.Field(alias="numGroundedArgs", description="Number of arguments that got actually grounded."),
    ] = None
    """
    Number of arguments that got actually grounded.
    """

    num_variables: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numVariables"),
        pydantic.Field(
            alias="numVariables",
            description="Number of arguments, possibly nested, that the Grounding Box tried to ground.",
        ),
    ] = None
    """
    Number of arguments, possibly nested, that the Grounding Box tried to ground.
    """

    num_variables_grounded: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numVariablesGrounded"),
        pydantic.Field(
            alias="numVariablesGrounded",
            description="Number of arguments, possibly nested, that the Grounding Box was able to ground. This includes ambiguously grounded arguments.",
        ),
    ] = None
    """
    Number of arguments, possibly nested, that the Grounding Box was able to ground. This includes ambiguously grounded arguments.
    """

    pgrp_output_format: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryGroundingSignalsPgrpOutputFormat],
        FieldMetadata(alias="pgrpOutputFormat"),
        pydantic.Field(
            alias="pgrpOutputFormat",
            description="PGRP outputs PROD_INTENT_FACTORY intent format by default. See go/intent-conversion-locations-in-sage. Experimental flags can change or make PGRP output additional intents formatted for PORTMON_FULFILLMENT (e.g. with RDs). This is used by the PortMon/ARM dark launch (go/arm-dark-launch-infra). Longer term, this will be replaced by DGS system-internal transformations (go/if-dgs).",
        ),
    ] = None
    """
    PGRP outputs PROD_INTENT_FACTORY intent format by default. See go/intent-conversion-locations-in-sage. Experimental flags can change or make PGRP output additional intents formatted for PORTMON_FULFILLMENT (e.g. with RDs). This is used by the PortMon/ARM dark launch (go/arm-dark-launch-infra). Longer term, this will be replaced by DGS system-internal transformations (go/if-dgs).
    """

    provenance: typing.Optional[KnowledgeAnswersIntentQueryGroundingSignalsProvenance] = None
    sentiment: typing.Optional[KnowledgeAnswersIntentQueryGroundingSignalsSentiment] = None
    uses_grounding_box: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="usesGroundingBox"),
        pydantic.Field(
            alias="usesGroundingBox",
            description="If true, then GroundingBox and PGRP are used in AnswersRewriter to process the intent. Other post-processing steps, including IGDP, are adjusted accordingly. Note this will be removed once GroundingBox is fully launched and all prod traffic goes through it. Before that happens, each IG that needs to go through GB and PGRP (post GB ranking pruning) will need to explicitly set this field to true. See http://go/gb-impl and http://go/gb-post-ranker-pruner for details.",
        ),
    ] = None
    """
    If true, then GroundingBox and PGRP are used in AnswersRewriter to process the intent. Other post-processing steps, including IGDP, are adjusted accordingly. Note this will be removed once GroundingBox is fully launched and all prod traffic goes through it. Before that happens, each IG that needs to go through GB and PGRP (post GB ranking pruning) will need to explicitly set this field to true. See http://go/gb-impl and http://go/gb-post-ranker-pruner for details.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
