

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_parsing_signals_source import KnowledgeAnswersIntentQueryParsingSignalsSource


class KnowledgeAnswersIntentQueryParsingSignals(UniversalBaseModel):
    """
    Parsing-related signals. Only horizontal signals should appear directly as fields on this message. Each domain should create their own extension for anything that they need to propagate down stream from AQUA. Note that this proto is not the same as the Superroot proto ParsingSignals (http://google3/knowledge/proto/scoring-signals.proto), which is a Superroot-specific signal used in Scoring. Next ID: 7
    """

    calibrated_parsing_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="calibratedParsingScore"),
        pydantic.Field(
            alias="calibratedParsingScore",
            description="A parsing score that is independently calibrated by each parser/IG, used by pre-fulfillment ranker, see http://go/prefulfillment-ranker.",
        ),
    ] = None
    """
    A parsing score that is independently calibrated by each parser/IG, used by pre-fulfillment ranker, see http://go/prefulfillment-ranker.
    """

    effective_arg_span_length: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="effectiveArgSpanLength"),
        pydantic.Field(
            alias="effectiveArgSpanLength",
            description='The total effective length of the spans for the arguments used to construct the parse. May include vertical specific adjustments. Eg: For the query [delete my 7 p.m. alarm called chicken] and intent Delete_alarm(alarm_object=RD(category=AlarmObject( label="chicken", trigger_time_datetime=<< 7 PM >>))), the effective argument span is "7 p.m." + "chicken" (total length of 13).',
        ),
    ] = None
    """
    The total effective length of the spans for the arguments used to construct the parse. May include vertical specific adjustments. Eg: For the query [delete my 7 p.m. alarm called chicken] and intent Delete_alarm(alarm_object=RD(category=AlarmObject( label="chicken", trigger_time_datetime=<< 7 PM >>))), the effective argument span is "7 p.m." + "chicken" (total length of 13).
    """

    in_query_max_effective_arg_span_length: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="inQueryMaxEffectiveArgSpanLength"),
        pydantic.Field(
            alias="inQueryMaxEffectiveArgSpanLength",
            description="This is a cross-intent feature which is calculated by iterating all intent candidates. This feature should be populated in post-IG stage (before GB).",
        ),
    ] = None
    """
    This is a cross-intent feature which is calculated by iterating all intent candidates. This feature should be populated in post-IG stage (before GB).
    """

    qrewrite_call_path_info_fingerprint: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="qrewriteCallPathInfoFingerprint"),
        pydantic.Field(
            alias="qrewriteCallPathInfoFingerprint",
            description='This proto holds the fingerprint of the call path info of QRewrite client (e.g. the QUS\'s phase like "RBT","QBT"; the QUS\'s candidate type like "Identity"; and the ACE\'s candidate type like "FuzzyMatcher").',
        ),
    ] = None
    """
    This proto holds the fingerprint of the call path info of QRewrite client (e.g. the QUS's phase like "RBT","QBT"; the QUS's candidate type like "Identity"; and the ACE's candidate type like "FuzzyMatcher").
    """

    source: typing.Optional[KnowledgeAnswersIntentQueryParsingSignalsSource] = pydantic.Field(default=None)
    """
    The parser that calibrated the parsing score below.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
