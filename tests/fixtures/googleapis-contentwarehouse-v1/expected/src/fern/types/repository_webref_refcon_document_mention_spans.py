

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_refcon_mention_spans import RepositoryWebrefRefconMentionSpans


class RepositoryWebrefRefconDocumentMentionSpans(UniversalBaseModel):
    """
    Encapsulates the textual mention spans extracted from a document, split per token.
    """

    mention_span: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefRefconMentionSpans]],
        FieldMetadata(alias="mentionSpan"),
        pydantic.Field(alias="mentionSpan", description="Per token mention spans."),
    ] = None
    """
    Per token mention spans.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
