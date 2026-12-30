

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .snippets_leadingtext_leading_text_annotation_piece import SnippetsLeadingtextLeadingTextAnnotationPiece
from .snippets_leadingtext_leading_text_annotation_piece_type import SnippetsLeadingtextLeadingTextAnnotationPieceType


class SnippetsLeadingtextLeadingTextAnnotation(UniversalBaseModel):
    """
    Leading text which may consist of multiple pieces.
    """

    piece: typing.Optional[typing.List[SnippetsLeadingtextLeadingTextAnnotationPiece]] = None
    piece_type: typing_extensions.Annotated[
        typing.Optional[SnippetsLeadingtextLeadingTextAnnotationPieceType],
        FieldMetadata(alias="pieceType"),
        pydantic.Field(alias="pieceType"),
    ] = None
    type: typing.Optional[int] = pydantic.Field(default=None)
    """
    Type of this leading text. Should be an enum of LeadingTextInfo.LeadingTextType
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
