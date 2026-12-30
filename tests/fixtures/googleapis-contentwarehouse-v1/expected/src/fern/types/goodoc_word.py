

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .goodoc_bounding_box import GoodocBoundingBox
from .goodoc_box_partitions import GoodocBoxPartitions
from .goodoc_label import GoodocLabel
from .goodoc_rotated_bounding_box import GoodocRotatedBoundingBox
from .goodoc_symbol import GoodocSymbol
from .goodoc_word_writing_direction import GoodocWordWritingDirection


class GoodocWord(UniversalBaseModel):
    """
    A word representation
    """

    baseline: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Baseline"),
        pydantic.Field(
            alias="Baseline",
            description="The baseline's y-axis offset from the bottom of the word's bounding box, given in pixels. (A value of 2, for instance, indicates the baseline is 2px above the bottom of the box.)",
        ),
    ] = None
    """
    The baseline's y-axis offset from the bottom of the word's bounding box, given in pixels. (A value of 2, for instance, indicates the baseline is 2px above the bottom of the box.)
    """

    box: typing_extensions.Annotated[
        typing.Optional[GoodocBoundingBox], FieldMetadata(alias="Box"), pydantic.Field(alias="Box")
    ] = None
    capline: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Capline"),
        pydantic.Field(
            alias="Capline",
            description="The capline is the y-axis offset from the top of the word bounding box. A positive value n indicates that capline is n-pixels above the top of this word.",
        ),
    ] = None
    """
    The capline is the y-axis offset from the top of the word bounding box. A positive value n indicates that capline is n-pixels above the top of this word.
    """

    compact_symbol_boxes: typing_extensions.Annotated[
        typing.Optional[GoodocBoxPartitions],
        FieldMetadata(alias="CompactSymbolBoxes"),
        pydantic.Field(
            alias="CompactSymbolBoxes",
            description='For space efficiency, we sometimes skip the detailed per-symbol bounding boxes in Symbol.Box, and use this coarser representation instead, where we just store Symbol boundaries within the Word box. Most client code should not have to worry directly about this, it should be handled in the deepest layers of writing/reading goodocs (for example, see Compress() and Uncompress() in ocean/goodoc/goovols-bigtable-volume.h). Note(viresh): I experimented with this compression, and here are some numbers for reference. If the zlib-compressed page goodoc string size was 100 to start with, then this compaction makes it 65. As a possible future relaxation to consider: if we add in, for each symbol, a "top" and "bottom" box offset then the size would be 75 (that\'s with "repeated int32 top/bottom_offset" fields inside BoxPartitions, instead of inside each symbol).',
        ),
    ] = None
    """
    For space efficiency, we sometimes skip the detailed per-symbol bounding boxes in Symbol.Box, and use this coarser representation instead, where we just store Symbol boundaries within the Word box. Most client code should not have to worry directly about this, it should be handled in the deepest layers of writing/reading goodocs (for example, see Compress() and Uncompress() in ocean/goodoc/goovols-bigtable-volume.h). Note(viresh): I experimented with this compression, and here are some numbers for reference. If the zlib-compressed page goodoc string size was 100 to start with, then this compaction makes it 65. As a possible future relaxation to consider: if we add in, for each symbol, a "top" and "bottom" box offset then the size would be 75 (that's with "repeated int32 top/bottom_offset" fields inside BoxPartitions, instead of inside each symbol).
    """

    confidence: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Confidence"),
        pydantic.Field(alias="Confidence", description="Word recognition confidence. Range depends upon OCR Engine."),
    ] = None
    """
    Word recognition confidence. Range depends upon OCR Engine.
    """

    is_from_dictionary: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsFromDictionary"),
        pydantic.Field(
            alias="IsFromDictionary",
            description="word. The meaning and range depends on the OCR engine or subsequent processing. Specifies whether the word was found",
        ),
    ] = None
    """
    word. The meaning and range depends on the OCR engine or subsequent processing. Specifies whether the word was found
    """

    is_identifier: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsIdentifier"),
        pydantic.Field(alias="IsIdentifier", description="a number True if word represents"),
    ] = None
    """
    a number True if word represents
    """

    is_last_in_sentence: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsLastInSentence"),
        pydantic.Field(
            alias="IsLastInSentence",
            description='True if the word is the last word in any sub-paragraph unit that functions at the same level of granularity as a sentence. Examples: "She hit the ball." (regular sentence) "Dewey defeats Truman" (heading) "The more, the merrier." (no verb) Note: not currently used. Code to set this was introduced in CL 7038338 and removed in OCL=10678722.',
        ),
    ] = None
    """
    True if the word is the last word in any sub-paragraph unit that functions at the same level of granularity as a sentence. Examples: "She hit the ball." (regular sentence) "Dewey defeats Truman" (heading) "The more, the merrier." (no verb) Note: not currently used. Code to set this was introduced in CL 7038338 and removed in OCL=10678722.
    """

    is_numeric: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsNumeric"),
        pydantic.Field(alias="IsNumeric", description="in the dictionary True if the word represents"),
    ] = None
    """
    in the dictionary True if the word represents
    """

    label: typing_extensions.Annotated[
        typing.Optional[GoodocLabel], FieldMetadata(alias="Label"), pydantic.Field(alias="Label")
    ] = None
    penalty: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Penalty"),
        pydantic.Field(alias="Penalty", description="Penalty for discordance of characters in a"),
    ] = None
    """
    Penalty for discordance of characters in a
    """

    rotated_box: typing_extensions.Annotated[
        typing.Optional[GoodocRotatedBoundingBox],
        FieldMetadata(alias="RotatedBox"),
        pydantic.Field(
            alias="RotatedBox", description="If RotatedBox is set, Box must be set as well. See RotatedBoundingBox."
        ),
    ] = None
    """
    If RotatedBox is set, Box must be set as well. See RotatedBoundingBox.
    """

    symbol: typing_extensions.Annotated[
        typing.Optional[typing.List[GoodocSymbol]],
        FieldMetadata(alias="Symbol"),
        pydantic.Field(alias="Symbol", description="Word characters, the text may"),
    ] = None
    """
    Word characters, the text may
    """

    alternates: typing.Optional["GoodocWordAlternates"] = None
    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    As a shortcut, the content API provides the text of words instead of individual symbols (NOTE: this is experimental). This is UTF8. And the main font for the word is stored in Label.CharLabel.
    """

    writing_direction: typing_extensions.Annotated[
        typing.Optional[GoodocWordWritingDirection],
        FieldMetadata(alias="writingDirection"),
        pydantic.Field(alias="writingDirection", description="Writing direction for this word."),
    ] = None
    """
    Writing direction for this word.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .goodoc_word_alternates import GoodocWordAlternates
from .goodoc_word_alternates_alternate import GoodocWordAlternatesAlternate

update_forward_refs(
    GoodocWord, GoodocWordAlternates=GoodocWordAlternates, GoodocWordAlternatesAlternate=GoodocWordAlternatesAlternate
)
