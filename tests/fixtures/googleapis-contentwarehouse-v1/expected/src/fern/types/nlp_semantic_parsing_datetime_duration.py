

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_datetime_duration_modifier import NlpSemanticParsingDatetimeDurationModifier
from .nlp_semantic_parsing_datetime_span import NlpSemanticParsingDatetimeSpan


class NlpSemanticParsingDatetimeDuration(UniversalBaseModel):
    """
    To represent unanchored durations - the length of a date/time expression not related to calendar in local context. E.g., "play first (DURATION: 5 minutes) of Yellow Submarine", "it takes (DURATION: more than 3 days) to finish." In contrast, queries like: "wake me up in 5 minutes" will be resolved to a AbsoluteDateTime since the query indicates that the reference is now. A duration can be turned into a range if either end is anchored.
    """

    eval_data: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingAnnotationEvalData"],
        FieldMetadata(alias="evalData"),
        pydantic.Field(
            alias="evalData",
            description="This field of the Duration message should not in general be used by outside clients of the grammar. It is intended to be used internally in Aqua for evaluation purposes. The rationale is that token counts depend on the particular tokenization used in Aqua which may be different from the one used by the client and may change from time to time. Outside clients should not create a dependency on the current tokenization used in Aqua.",
        ),
    ] = None
    """
    This field of the Duration message should not in general be used by outside clients of the grammar. It is intended to be used internally in Aqua for evaluation purposes. The rationale is that token counts depend on the particular tokenization used in Aqua which may be different from the one used by the client and may change from time to time. Outside clients should not create a dependency on the current tokenization used in Aqua.
    """

    modifier: typing.Optional[NlpSemanticParsingDatetimeDurationModifier] = pydantic.Field(default=None)
    """
    For expressions such as "about 2 hrs".
    """

    quantity: typing.Optional["NlpSemanticParsingDatetimeQuantity"] = None
    span: typing.Optional[NlpSemanticParsingDatetimeSpan] = pydantic.Field(default=None)
    """
    See comments of Span.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_annotation_eval_data import NlpSemanticParsingAnnotationEvalData
from .nlp_semantic_parsing_datetime_quantity import NlpSemanticParsingDatetimeQuantity

update_forward_refs(
    NlpSemanticParsingDatetimeDuration,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
    NlpSemanticParsingDatetimeQuantity=NlpSemanticParsingDatetimeQuantity,
)
