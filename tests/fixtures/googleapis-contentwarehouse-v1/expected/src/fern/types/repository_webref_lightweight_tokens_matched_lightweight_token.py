

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_lightweight_tokens_matched_lightweight_token_type import (
    RepositoryWebrefLightweightTokensMatchedLightweightTokenType,
)


class RepositoryWebrefLightweightTokensMatchedLightweightToken(UniversalBaseModel):
    """
    Necessary information of lightweight token pattern with entity retrieval to pass to downstream clients. For example: FpTokenRange: normalized_text: "zurichben" language: Hungarian retrieved_entity: /m/08966 (with name "zurich") will get: MatchedLightweightToken: LightweightTokenType: "LOCATIVE" begin_offset: 6 end_offset: 9 pattern_id: 8141703461898598811 source_entity_index: 0 FpTokenRange: normalized_text: "egyesult allamokott" language: Hungarian retrieved_entity: /m/09c7w0 (with name "egyesult allamok") will get: MatchedLightweightToken: LightweightTokenType: "LOCATIVE" begin_offset: 16 end_offset: 19 pattern_id: 10449962977910715124 source_entity_index: 0 Note that begin_offset and end_offset marks the input byte range of the matched input text. For example, if the input text is [tannlegas] in Norwegian, this matches with the rewrite rule "*e:*as" to transform "tannlegas" to "tannlege". The matched byte range is [7, 9) on "as", therefore begin_offset = 7 and end_offset = 9. This must not be confused with the rewritten range [7, 8) on "e". Also, keep in mind these are byte offsets, not codepoints.
    """

    additional_begin_offset: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="additionalBeginOffset"),
        pydantic.Field(
            alias="additionalBeginOffset",
            description="The byte offset of the beging of the additional lightweight token match. e.g. the prefix pattern of the circumfix.",
        ),
    ] = None
    """
    The byte offset of the beging of the additional lightweight token match. e.g. the prefix pattern of the circumfix.
    """

    additional_end_offset: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="additionalEndOffset"),
        pydantic.Field(
            alias="additionalEndOffset",
            description="The byte offset of the end of the additional lightweight token match. e.g. the suffix pattern of the circumfix.",
        ),
    ] = None
    """
    The byte offset of the end of the additional lightweight token match. e.g. the suffix pattern of the circumfix.
    """

    begin_offset: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="beginOffset"),
        pydantic.Field(
            alias="beginOffset",
            description="The byte offset of the begin of the lightweight token match within each range. The default value of -1 (std::string::npos) means that there's no affix or adposition detected.",
        ),
    ] = None
    """
    The byte offset of the begin of the lightweight token match within each range. The default value of -1 (std::string::npos) means that there's no affix or adposition detected.
    """

    end_offset: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="endOffset"),
        pydantic.Field(
            alias="endOffset",
            description="The byte offset of the end of the lightweight token match within each range. The default value of 0 means that there's no affix or adposition detected.",
        ),
    ] = None
    """
    The byte offset of the end of the lightweight token match within each range. The default value of 0 means that there's no affix or adposition detected.
    """

    pattern_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="patternId"),
        pydantic.Field(
            alias="patternId",
            description="Matched pattern Id which will be used to retrieve back pattern features. Pattern id is only populated for Enricher model.",
        ),
    ] = None
    """
    Matched pattern Id which will be used to retrieve back pattern features. Pattern id is only populated for Enricher model.
    """

    source_entity_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sourceEntityIndex"),
        pydantic.Field(
            alias="sourceEntityIndex",
            description="The index of the source entity in the resulting WebrefEntities or WebrefEntitiesWrapper, to which the lightweight token rule is applied. This field is only populated at the end of Qref scorer when we are sure which source entity should output.",
        ),
    ] = None
    """
    The index of the source entity in the resulting WebrefEntities or WebrefEntitiesWrapper, to which the lightweight token rule is applied. This field is only populated at the end of Qref scorer when we are sure which source entity should output.
    """

    type: typing.Optional[RepositoryWebrefLightweightTokensMatchedLightweightTokenType] = pydantic.Field(default=None)
    """
    The type of the lightweight token match, which provides the semantic information.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
