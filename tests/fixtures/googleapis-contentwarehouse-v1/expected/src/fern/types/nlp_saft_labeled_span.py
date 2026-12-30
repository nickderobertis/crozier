

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSaftLabeledSpan(UniversalBaseModel):
    """
    A generic span, possibly with an associated label. The span may be defined by either byte-level or token-level boundaries.
    """

    byte_end: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="byteEnd"),
        pydantic.Field(alias="byteEnd", description="note: inclusive"),
    ] = None
    """
    note: inclusive
    """

    byte_start: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="byteStart"),
        pydantic.Field(alias="byteStart", description="The indices of the first and last byte covered by the span."),
    ] = None
    """
    The indices of the first and last byte covered by the span.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    The label associated with the span.
    """

    label_scores: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, float]],
        FieldMetadata(alias="labelScores"),
        pydantic.Field(
            alias="labelScores", description="Optionally stores alternative labels with associated scores for the span."
        ),
    ] = None
    """
    Optionally stores alternative labels with associated scores for the span.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    A score associated with the span.
    """

    token_end: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="tokenEnd"),
        pydantic.Field(alias="tokenEnd", description="note: inclusive"),
    ] = None
    """
    note: inclusive
    """

    token_start: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="tokenStart"),
        pydantic.Field(alias="tokenStart", description="The indices of the first and last token covered by the span."),
    ] = None
    """
    The indices of the first and last token covered by the span.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
