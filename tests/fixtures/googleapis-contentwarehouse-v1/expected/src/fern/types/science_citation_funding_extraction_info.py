

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .science_citation_funding_extraction_info_cleared_funding import ScienceCitationFundingExtractionInfoClearedFunding
from .science_citation_funding_extraction_info_doc_part import ScienceCitationFundingExtractionInfoDocPart
from .science_citation_funding_extraction_info_parse_section import ScienceCitationFundingExtractionInfoParseSection
from .science_citation_funding_extraction_info_source import ScienceCitationFundingExtractionInfoSource


class ScienceCitationFundingExtractionInfo(UniversalBaseModel):
    """
    Holds information about the source of the funding entry.
    """

    cleared_funding: typing_extensions.Annotated[
        typing.Optional[ScienceCitationFundingExtractionInfoClearedFunding],
        FieldMetadata(alias="ClearedFunding"),
        pydantic.Field(
            alias="ClearedFunding",
            description="Set when we clear all extracted funding from this citation in the parser.",
        ),
    ] = None
    """
    Set when we clear all extracted funding from this citation in the parser.
    """

    debug_funding_text_block: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DebugFundingTextBlock"),
        pydantic.Field(
            alias="DebugFundingTextBlock",
            description="Text block context from which the funding entry was extracted. Optionally filled and intended to be used for offline analysis.",
        ),
    ] = None
    """
    Text block context from which the funding entry was extracted. Optionally filled and intended to be used for offline analysis.
    """

    doc_part: typing_extensions.Annotated[
        typing.Optional[ScienceCitationFundingExtractionInfoDocPart],
        FieldMetadata(alias="DocPart"),
        pydantic.Field(alias="DocPart"),
    ] = None
    parse_section: typing_extensions.Annotated[
        typing.Optional[ScienceCitationFundingExtractionInfoParseSection],
        FieldMetadata(alias="ParseSection"),
        pydantic.Field(alias="ParseSection"),
    ] = None
    source: typing_extensions.Annotated[
        typing.Optional[ScienceCitationFundingExtractionInfoSource],
        FieldMetadata(alias="Source"),
        pydantic.Field(alias="Source"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
