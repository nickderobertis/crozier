

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .goodoc_bounding_box import GoodocBoundingBox
from .goodoc_font_size_stats import GoodocFontSizeStats


class GoodocSummaryStats(UniversalBaseModel):
    """
    Goodoc stats for a range of elements, such as one page or a whole book. These stats can be computed using the SummaryStatsCollector class. Some range stats are pre-computed and stored in goodocs/volumes (eg., Page.stats below, and Ocean's CA_VolumeResult.goodoc_stats).
    """

    estimated_font_sizes: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="estimatedFontSizes"),
        pydantic.Field(
            alias="estimatedFontSizes",
            description="This flag is set if the histogram above has been derived by estimating font sizes from CharLabel.CharacterHeight; that happens if the FontSize field is constant, as has happened with Abbyy 9.",
        ),
    ] = None
    """
    This flag is set if the histogram above has been derived by estimating font sizes from CharLabel.CharacterHeight; that happens if the FontSize field is constant, as has happened with Abbyy 9.
    """

    font_size_histogram: typing_extensions.Annotated[
        typing.Optional[typing.List[GoodocFontSizeStats]],
        FieldMetadata(alias="fontSizeHistogram"),
        pydantic.Field(
            alias="fontSizeHistogram",
            description="Symbol counts (and other attributes) for each distinct CharLabel.FontId and FontSize; histogram is in decreasing order of symbol count",
        ),
    ] = None
    """
    Symbol counts (and other attributes) for each distinct CharLabel.FontId and FontSize; histogram is in decreasing order of symbol count
    """

    mean_symbols_per_block: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="meanSymbolsPerBlock"), pydantic.Field(alias="meanSymbolsPerBlock")
    ] = None
    mean_symbols_per_line: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="meanSymbolsPerLine"), pydantic.Field(alias="meanSymbolsPerLine")
    ] = None
    mean_symbols_per_paragraph: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="meanSymbolsPerParagraph"),
        pydantic.Field(alias="meanSymbolsPerParagraph"),
    ] = None
    mean_symbols_per_word: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="meanSymbolsPerWord"), pydantic.Field(alias="meanSymbolsPerWord")
    ] = None
    mean_words_per_block: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="meanWordsPerBlock"), pydantic.Field(alias="meanWordsPerBlock")
    ] = None
    mean_words_per_line: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="meanWordsPerLine"), pydantic.Field(alias="meanWordsPerLine")
    ] = None
    mean_words_per_paragraph: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="meanWordsPerParagraph"),
        pydantic.Field(alias="meanWordsPerParagraph"),
    ] = None
    median_block_space: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="medianBlockSpace"),
        pydantic.Field(alias="medianBlockSpace", description="bottom to next top in flow on page"),
    ] = None
    """
    bottom to next top in flow on page
    """

    median_even_printed_box: typing_extensions.Annotated[
        typing.Optional[GoodocBoundingBox],
        FieldMetadata(alias="medianEvenPrintedBox"),
        pydantic.Field(alias="medianEvenPrintedBox", description="0,2,4.."),
    ] = None
    """
    0,2,4..
    """

    median_full_even_printed_box: typing_extensions.Annotated[
        typing.Optional[GoodocBoundingBox],
        FieldMetadata(alias="medianFullEvenPrintedBox"),
        pydantic.Field(alias="medianFullEvenPrintedBox"),
    ] = None
    median_full_odd_printed_box: typing_extensions.Annotated[
        typing.Optional[GoodocBoundingBox],
        FieldMetadata(alias="medianFullOddPrintedBox"),
        pydantic.Field(alias="medianFullOddPrintedBox"),
    ] = None
    median_full_printed_box: typing_extensions.Annotated[
        typing.Optional[GoodocBoundingBox],
        FieldMetadata(alias="medianFullPrintedBox"),
        pydantic.Field(
            alias="medianFullPrintedBox",
            description="Each median_full*_printed_box includes page header/footer but still excludes all graphic blocks",
        ),
    ] = None
    """
    Each median_full*_printed_box includes page header/footer but still excludes all graphic blocks
    """

    median_height: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="medianHeight"), pydantic.Field(alias="medianHeight")
    ] = None
    median_horizontal_dpi: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="medianHorizontalDpi"), pydantic.Field(alias="medianHorizontalDpi")
    ] = None
    median_line_height: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="medianLineHeight"),
        pydantic.Field(alias="medianLineHeight", description="top to bottom"),
    ] = None
    """
    top to bottom
    """

    median_line_space: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="medianLineSpace"),
        pydantic.Field(alias="medianLineSpace", description="bottom to next top in para"),
    ] = None
    """
    bottom to next top in para
    """

    median_line_span: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="medianLineSpan"),
        pydantic.Field(alias="medianLineSpan", description="top to next top in para"),
    ] = None
    """
    top to next top in para
    """

    median_odd_printed_box: typing_extensions.Annotated[
        typing.Optional[GoodocBoundingBox],
        FieldMetadata(alias="medianOddPrintedBox"),
        pydantic.Field(alias="medianOddPrintedBox", description="1,3,5.."),
    ] = None
    """
    1,3,5..
    """

    median_paragraph_indent: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="medianParagraphIndent"),
        pydantic.Field(alias="medianParagraphIndent", description="leading space on first line"),
    ] = None
    """
    leading space on first line
    """

    median_paragraph_space: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="medianParagraphSpace"),
        pydantic.Field(alias="medianParagraphSpace", description="bottom to next top in block"),
    ] = None
    """
    bottom to next top in block
    """

    median_printed_box: typing_extensions.Annotated[
        typing.Optional[GoodocBoundingBox],
        FieldMetadata(alias="medianPrintedBox"),
        pydantic.Field(
            alias="medianPrintedBox",
            description="Each median*_printed_box excludes page header/footer and all graphic blocks",
        ),
    ] = None
    """
    Each median*_printed_box excludes page header/footer and all graphic blocks
    """

    median_symbols_per_block: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="medianSymbolsPerBlock"),
        pydantic.Field(alias="medianSymbolsPerBlock"),
    ] = None
    median_symbols_per_line: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="medianSymbolsPerLine"), pydantic.Field(alias="medianSymbolsPerLine")
    ] = None
    median_symbols_per_paragraph: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="medianSymbolsPerParagraph"),
        pydantic.Field(alias="medianSymbolsPerParagraph"),
    ] = None
    median_symbols_per_word: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="medianSymbolsPerWord"), pydantic.Field(alias="medianSymbolsPerWord")
    ] = None
    median_vertical_dpi: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="medianVerticalDpi"), pydantic.Field(alias="medianVerticalDpi")
    ] = None
    median_width: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="medianWidth"), pydantic.Field(alias="medianWidth")
    ] = None
    median_words_per_block: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="medianWordsPerBlock"), pydantic.Field(alias="medianWordsPerBlock")
    ] = None
    median_words_per_line: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="medianWordsPerLine"), pydantic.Field(alias="medianWordsPerLine")
    ] = None
    median_words_per_paragraph: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="medianWordsPerParagraph"),
        pydantic.Field(alias="medianWordsPerParagraph"),
    ] = None
    num_block_spaces: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numBlockSpaces"),
        pydantic.Field(
            alias="numBlockSpaces", description="blocks that have a successor block within their flow on their page"
        ),
    ] = None
    """
    blocks that have a successor block within their flow on their page
    """

    num_blocks: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numBlocks"),
        pydantic.Field(
            alias="numBlocks",
            description='------ Block stats Median symbols and words omit junk, header and footer blocks; they are intended to be a measure of the typical "content" block. There can still be substantial differences between means and medians; however, block values will generally exceed paragraph values (not the case when headers and footers are included).',
        ),
    ] = None
    """
    ------ Block stats Median symbols and words omit junk, header and footer blocks; they are intended to be a measure of the typical "content" block. There can still be substantial differences between means and medians; however, block values will generally exceed paragraph values (not the case when headers and footers are included).
    """

    num_line_spaces: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numLineSpaces"),
        pydantic.Field(
            alias="numLineSpaces", description="Lines (out of num_lines) that have a successor line within their para"
        ),
    ] = None
    """
    Lines (out of num_lines) that have a successor line within their para
    """

    num_lines: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numLines"),
        pydantic.Field(
            alias="numLines",
            description='------ Line stats "top" corresponds to the highest ascender and "bottom" to the lowest descender.',
        ),
    ] = None
    """
    ------ Line stats "top" corresponds to the highest ascender and "bottom" to the lowest descender.
    """

    num_non_graphic_blocks: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numNonGraphicBlocks"), pydantic.Field(alias="numNonGraphicBlocks")
    ] = None
    num_pages: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numPages"),
        pydantic.Field(alias="numPages", description="------ Page stats."),
    ] = None
    """
    ------ Page stats.
    """

    num_paragraph_spaces: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numParagraphSpaces"),
        pydantic.Field(alias="numParagraphSpaces", description="paras that have a successor para within their block"),
    ] = None
    """
    paras that have a successor para within their block
    """

    num_paragraphs: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numParagraphs"),
        pydantic.Field(
            alias="numParagraphs",
            description='------ Paragraph stats Median symbols and words omit junk, header and footer blocks; they are intended to be a measure of the typical "content" paragraph. There can still be substantial differences between means and medians, particularly if a table is present (every cell is a paragraph).',
        ),
    ] = None
    """
    ------ Paragraph stats Median symbols and words omit junk, header and footer blocks; they are intended to be a measure of the typical "content" paragraph. There can still be substantial differences between means and medians, particularly if a table is present (every cell is a paragraph).
    """

    num_symbols: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numSymbols"),
        pydantic.Field(alias="numSymbols", description="------ Symbol stats"),
    ] = None
    """
    ------ Symbol stats
    """

    num_words: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numWords"),
        pydantic.Field(alias="numWords", description="------ Word stats"),
    ] = None
    """
    ------ Word stats
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
