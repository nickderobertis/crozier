

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_lightweight_tokens_matched_lightweight_token import (
    RepositoryWebrefLightweightTokensMatchedLightweightToken,
)


class RepositoryWebrefLightweightTokensPerMentionLightweightToken(UniversalBaseModel):
    """
    Collects all lightweight token patterns for each CandidateMention or Mention.
    """

    matched_lightweight_token: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefLightweightTokensMatchedLightweightToken]],
        FieldMetadata(alias="matchedLightweightToken"),
        pydantic.Field(alias="matchedLightweightToken"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
