

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_saft_morphology import NlpSaftMorphology
from .nlp_saft_token_break_level import NlpSaftTokenBreakLevel
from .proto2bridge_message_set import Proto2BridgeMessageSet


class NlpSaftToken(UniversalBaseModel):
    """
    A document token marks a span of bytes in the document text as a token or word. Next available index: 16.
    """

    break_level: typing_extensions.Annotated[
        typing.Optional[NlpSaftTokenBreakLevel], FieldMetadata(alias="breakLevel"), pydantic.Field(alias="breakLevel")
    ] = None
    break_skipped_text: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="breakSkippedText"),
        pydantic.Field(
            alias="breakSkippedText",
            description="Whether the break skipped over non-tag text (excluding script/style).",
        ),
    ] = None
    """
    Whether the break skipped over non-tag text (excluding script/style).
    """

    category: typing.Optional[str] = pydantic.Field(default=None)
    """
    Coarse-grained word category for token. See README.categories for category inventory.
    """

    end: typing.Optional[int] = None
    head: typing.Optional[int] = pydantic.Field(default=None)
    """
    Head of this token in the dependency tree: the id of the token which has an arc going to this one. If it is the root token of a sentence, then it is set to -1.
    """

    info: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Annotation for this token.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    Label for dependency relation between this token and its head. See README.labels for label inventory.
    """

    lemma: typing.Optional[str] = pydantic.Field(default=None)
    """
    Word lemma. This is only filled if the lemma is different from the word form.
    """

    morph: typing.Optional[NlpSaftMorphology] = pydantic.Field(default=None)
    """
    Morphology information.
    """

    script_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="scriptCode"),
        pydantic.Field(
            alias="scriptCode",
            description="A string representation (typically four letters, sometimes longer) of the token's Unicode script code, based on BCP 47/CLDR, capitalized according to ISO 15924. See i18n/identifiers/scriptcode.h for details.",
        ),
    ] = None
    """
    A string representation (typically four letters, sometimes longer) of the token's Unicode script code, based on BCP 47/CLDR, capitalized according to ISO 15924. See i18n/identifiers/scriptcode.h for details.
    """

    start: typing.Optional[int] = pydantic.Field(default=None)
    """
    [start, end] describe the inclusive byte range of the UTF-8 encoded token in document.text. End gives the index of the last byte, which may be a UTF-8 continuation byte, and the length in bytes is end - start + 1. begin/end options are for goldmine AnnotationsFinder to locate the offsets of saft tokens. Start is inclusive by default and end is marked.
    """

    tag: typing.Optional[str] = pydantic.Field(default=None)
    """
    Part-of-speech tag for token. See README.tags for tag inventory.
    """

    tag_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="tagConfidence"),
        pydantic.Field(
            alias="tagConfidence",
            description="Confidence score for the tag prediction -- should be interpreted as a probability estimate that the tag is correct.",
        ),
    ] = None
    """
    Confidence score for the tag prediction -- should be interpreted as a probability estimate that the tag is correct.
    """

    text_properties: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="textProperties"), pydantic.Field(alias="textProperties")
    ] = None
    word: typing.Optional[str] = pydantic.Field(default=None)
    """
    Token word form. This may not be identical to the original. For example, in goldmine annotation we do UTF-8 normalization and punctuation normalization. The punctuation normalization includes inferring the directionality of straight doublequotes -- that is, we map " to open quote (``) or close quote (''), and sometimes we get it wrong. SAFT processing in other contexts (such as queries in qrewrite) involves different normalizations.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
