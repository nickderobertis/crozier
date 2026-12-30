

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_expression_status_status import NlpSemanticParsingExpressionStatusStatus


class NlpSemanticParsingExpressionStatus(UniversalBaseModel):
    """
    Status indicating whether the user has finished expressing their intended semantics during a streaming interaction. Semantics are partially expressed when later, unprompted user input is expected to modify the semantics. Future inputs are typically additional speech or continued modification of argument text in form field. These inputs can trigger modifications including adding arguments, changing the intent, or modifying existing arguments. Sensing this status can be done both directly and indirectly. Fluid Actions directly detects this status as the user moves between, or enters and leaves, argument form fields. Understanding indirectly detects this status by the pace of the user's speech, the semantics of the language, and the user's intonation. See go/streaming-nlu-fulfilment-protocol-v1 for details about how it is used in the Streaming NLU Fulfillment protocol.
    """

    status: typing.Optional[NlpSemanticParsingExpressionStatusStatus] = None
    text_completeness_probability: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="textCompletenessProbability"),
        pydantic.Field(
            alias="textCompletenessProbability",
            description="Completeness probability as calculated by the parser's completeness layer.",
        ),
    ] = None
    """
    Completeness probability as calculated by the parser's completeness layer.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
