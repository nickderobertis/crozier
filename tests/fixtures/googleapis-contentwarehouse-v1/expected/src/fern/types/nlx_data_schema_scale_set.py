

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .multiscale_field_presence import MultiscaleFieldPresence
from .multiscale_layer_presence import MultiscaleLayerPresence
from .nlx_data_schema_byte import NlxDataSchemaByte
from .nlx_data_schema_character import NlxDataSchemaCharacter
from .nlx_data_schema_document import NlxDataSchemaDocument
from .nlx_data_schema_entity import NlxDataSchemaEntity
from .nlx_data_schema_language_span import NlxDataSchemaLanguageSpan
from .nlx_data_schema_mention import NlxDataSchemaMention
from .nlx_data_schema_paragraph import NlxDataSchemaParagraph
from .nlx_data_schema_sentence import NlxDataSchemaSentence
from .nlx_data_schema_token import NlxDataSchemaToken


class NlxDataSchemaScaleSet(UniversalBaseModel):
    """
    Standard NLX data schema.
    """

    byte: typing.Optional[typing.List[NlxDataSchemaByte]] = None
    byte_document_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="byteDocumentPresence"),
        pydantic.Field(
            alias="byteDocumentPresence",
            description="Metadata for which layer (scale) fields are present. WARNING: CURRENT USAGE IS AD HOC, DO NOT RELY ON THESE BEING POPULATED CORRECTLY. This should improve in v2.",
        ),
    ] = None
    """
    Metadata for which layer (scale) fields are present. WARNING: CURRENT USAGE IS AD HOC, DO NOT RELY ON THESE BEING POPULATED CORRECTLY. This should improve in v2.
    """

    byte_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleLayerPresence],
        FieldMetadata(alias="bytePresence"),
        pydantic.Field(
            alias="bytePresence",
            description="Metadata for which layers (scales) are present. WARNING: CURRENT USAGE IS AD HOC, DO NOT RELY ON THESE BEING POPULATED CORRECTLY. This should improve in v2.",
        ),
    ] = None
    """
    Metadata for which layers (scales) are present. WARNING: CURRENT USAGE IS AD HOC, DO NOT RELY ON THESE BEING POPULATED CORRECTLY. This should improve in v2.
    """

    character: typing.Optional[typing.List[NlxDataSchemaCharacter]] = None
    character_document_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="characterDocumentPresence"),
        pydantic.Field(alias="characterDocumentPresence"),
    ] = None
    character_paragraph_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="characterParagraphPresence"),
        pydantic.Field(alias="characterParagraphPresence"),
    ] = None
    character_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleLayerPresence],
        FieldMetadata(alias="characterPresence"),
        pydantic.Field(alias="characterPresence"),
    ] = None
    character_sentence_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="characterSentencePresence"),
        pydantic.Field(alias="characterSentencePresence"),
    ] = None
    character_text_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="characterTextPresence"),
        pydantic.Field(alias="characterTextPresence"),
    ] = None
    character_token_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="characterTokenPresence"),
        pydantic.Field(alias="characterTokenPresence"),
    ] = None
    document: typing.Optional[typing.List[NlxDataSchemaDocument]] = None
    document_author_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="documentAuthorPresence"),
        pydantic.Field(alias="documentAuthorPresence"),
    ] = None
    document_bytes_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="documentBytesPresence"),
        pydantic.Field(alias="documentBytesPresence"),
    ] = None
    document_characters_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="documentCharactersPresence"),
        pydantic.Field(alias="documentCharactersPresence"),
    ] = None
    document_id_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="documentIdPresence"),
        pydantic.Field(alias="documentIdPresence"),
    ] = None
    document_language_code_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="documentLanguageCodePresence"),
        pydantic.Field(alias="documentLanguageCodePresence"),
    ] = None
    document_language_spans_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="documentLanguageSpansPresence"),
        pydantic.Field(alias="documentLanguageSpansPresence"),
    ] = None
    document_mentions_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="documentMentionsPresence"),
        pydantic.Field(alias="documentMentionsPresence"),
    ] = None
    document_paragraphs_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="documentParagraphsPresence"),
        pydantic.Field(alias="documentParagraphsPresence"),
    ] = None
    document_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleLayerPresence],
        FieldMetadata(alias="documentPresence"),
        pydantic.Field(alias="documentPresence"),
    ] = None
    document_sentences_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="documentSentencesPresence"),
        pydantic.Field(alias="documentSentencesPresence"),
    ] = None
    document_text_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="documentTextPresence"),
        pydantic.Field(alias="documentTextPresence"),
    ] = None
    document_tokens_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="documentTokensPresence"),
        pydantic.Field(alias="documentTokensPresence"),
    ] = None
    document_url_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="documentUrlPresence"),
        pydantic.Field(alias="documentUrlPresence"),
    ] = None
    entity: typing.Optional[typing.List[NlxDataSchemaEntity]] = None
    entity_gender_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="entityGenderPresence"),
        pydantic.Field(alias="entityGenderPresence"),
    ] = None
    entity_mid_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="entityMidPresence"),
        pydantic.Field(alias="entityMidPresence"),
    ] = None
    entity_name_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="entityNamePresence"),
        pydantic.Field(alias="entityNamePresence"),
    ] = None
    entity_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleLayerPresence],
        FieldMetadata(alias="entityPresence"),
        pydantic.Field(alias="entityPresence"),
    ] = None
    entity_type_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="entityTypePresence"),
        pydantic.Field(alias="entityTypePresence"),
    ] = None
    language_span: typing_extensions.Annotated[
        typing.Optional[typing.List[NlxDataSchemaLanguageSpan]],
        FieldMetadata(alias="languageSpan"),
        pydantic.Field(alias="languageSpan"),
    ] = None
    language_span_bytes_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="languageSpanBytesPresence"),
        pydantic.Field(alias="languageSpanBytesPresence"),
    ] = None
    language_span_characters_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="languageSpanCharactersPresence"),
        pydantic.Field(alias="languageSpanCharactersPresence"),
    ] = None
    language_span_document_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="languageSpanDocumentPresence"),
        pydantic.Field(alias="languageSpanDocumentPresence"),
    ] = None
    language_span_language_code_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="languageSpanLanguageCodePresence"),
        pydantic.Field(alias="languageSpanLanguageCodePresence"),
    ] = None
    language_span_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleLayerPresence],
        FieldMetadata(alias="languageSpanPresence"),
        pydantic.Field(alias="languageSpanPresence"),
    ] = None
    mention: typing.Optional[typing.List[NlxDataSchemaMention]] = None
    mention_bytes_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="mentionBytesPresence"),
        pydantic.Field(alias="mentionBytesPresence"),
    ] = None
    mention_document_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="mentionDocumentPresence"),
        pydantic.Field(alias="mentionDocumentPresence"),
    ] = None
    mention_entity_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="mentionEntityPresence"),
        pydantic.Field(alias="mentionEntityPresence"),
    ] = None
    mention_kind_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="mentionKindPresence"),
        pydantic.Field(alias="mentionKindPresence"),
    ] = None
    mention_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleLayerPresence],
        FieldMetadata(alias="mentionPresence"),
        pydantic.Field(alias="mentionPresence"),
    ] = None
    mention_text_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="mentionTextPresence"),
        pydantic.Field(alias="mentionTextPresence"),
    ] = None
    mention_tokens_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="mentionTokensPresence"),
        pydantic.Field(alias="mentionTokensPresence"),
    ] = None
    mention_type_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="mentionTypePresence"),
        pydantic.Field(alias="mentionTypePresence"),
    ] = None
    paragraph: typing.Optional[typing.List[NlxDataSchemaParagraph]] = None
    paragraph_bytes_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="paragraphBytesPresence"),
        pydantic.Field(alias="paragraphBytesPresence"),
    ] = None
    paragraph_characters_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="paragraphCharactersPresence"),
        pydantic.Field(alias="paragraphCharactersPresence"),
    ] = None
    paragraph_document_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="paragraphDocumentPresence"),
        pydantic.Field(alias="paragraphDocumentPresence"),
    ] = None
    paragraph_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleLayerPresence],
        FieldMetadata(alias="paragraphPresence"),
        pydantic.Field(alias="paragraphPresence"),
    ] = None
    paragraph_sentences_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="paragraphSentencesPresence"),
        pydantic.Field(alias="paragraphSentencesPresence"),
    ] = None
    paragraph_text_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="paragraphTextPresence"),
        pydantic.Field(alias="paragraphTextPresence"),
    ] = None
    paragraph_tokens_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="paragraphTokensPresence"),
        pydantic.Field(alias="paragraphTokensPresence"),
    ] = None
    sentence: typing.Optional[typing.List[NlxDataSchemaSentence]] = None
    sentence_bytes_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="sentenceBytesPresence"),
        pydantic.Field(alias="sentenceBytesPresence"),
    ] = None
    sentence_characters_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="sentenceCharactersPresence"),
        pydantic.Field(alias="sentenceCharactersPresence"),
    ] = None
    sentence_document_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="sentenceDocumentPresence"),
        pydantic.Field(alias="sentenceDocumentPresence"),
    ] = None
    sentence_paragraph_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="sentenceParagraphPresence"),
        pydantic.Field(alias="sentenceParagraphPresence"),
    ] = None
    sentence_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleLayerPresence],
        FieldMetadata(alias="sentencePresence"),
        pydantic.Field(alias="sentencePresence"),
    ] = None
    sentence_text_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="sentenceTextPresence"),
        pydantic.Field(alias="sentenceTextPresence"),
    ] = None
    sentence_tokens_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="sentenceTokensPresence"),
        pydantic.Field(alias="sentenceTokensPresence"),
    ] = None
    token: typing.Optional[typing.List[NlxDataSchemaToken]] = None
    token_bytes_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="tokenBytesPresence"),
        pydantic.Field(alias="tokenBytesPresence"),
    ] = None
    token_characters_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="tokenCharactersPresence"),
        pydantic.Field(alias="tokenCharactersPresence"),
    ] = None
    token_dependency_head_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="tokenDependencyHeadPresence"),
        pydantic.Field(alias="tokenDependencyHeadPresence"),
    ] = None
    token_dependency_label_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="tokenDependencyLabelPresence"),
        pydantic.Field(alias="tokenDependencyLabelPresence"),
    ] = None
    token_dependency_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="tokenDependencyPresence"),
        pydantic.Field(alias="tokenDependencyPresence"),
    ] = None
    token_document_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="tokenDocumentPresence"),
        pydantic.Field(alias="tokenDocumentPresence"),
    ] = None
    token_paragraph_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="tokenParagraphPresence"),
        pydantic.Field(alias="tokenParagraphPresence"),
    ] = None
    token_pos_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="tokenPosPresence"),
        pydantic.Field(alias="tokenPosPresence"),
    ] = None
    token_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleLayerPresence],
        FieldMetadata(alias="tokenPresence"),
        pydantic.Field(alias="tokenPresence"),
    ] = None
    token_sentence_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="tokenSentencePresence"),
        pydantic.Field(alias="tokenSentencePresence"),
    ] = None
    token_text_presence: typing_extensions.Annotated[
        typing.Optional[MultiscaleFieldPresence],
        FieldMetadata(alias="tokenTextPresence"),
        pydantic.Field(alias="tokenTextPresence"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
