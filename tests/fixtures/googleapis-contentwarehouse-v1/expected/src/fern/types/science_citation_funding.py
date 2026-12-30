

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .science_citation_funding_extraction_info import ScienceCitationFundingExtractionInfo


class ScienceCitationFunding(UniversalBaseModel):
    agency: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Agency"),
        pydantic.Field(alias="Agency", description="values are from FundingAgency enum"),
    ] = None
    """
    values are from FundingAgency enum
    """

    agency_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AgencyName"),
        pydantic.Field(
            alias="AgencyName",
            description="Text name of the agency. For analysis. Plus for agencies that don't have an enum.",
        ),
    ] = None
    """
    Text name of the agency. For analysis. Plus for agencies that don't have an enum.
    """

    debug_extraction_info: typing_extensions.Annotated[
        typing.Optional[typing.List[ScienceCitationFundingExtractionInfo]],
        FieldMetadata(alias="DebugExtractionInfo"),
        pydantic.Field(
            alias="DebugExtractionInfo",
            description="Funding entries for the same agency and grant number can be merged during our extraction process so we maintain a record of all the deduped ExtractionInfo messages within the remaining entry.",
        ),
    ] = None
    """
    Funding entries for the same agency and grant number can be merged during our extraction process so we maintain a record of all the deduped ExtractionInfo messages within the remaining entry.
    """

    debug_funding_text_block: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DebugFundingTextBlock"),
        pydantic.Field(
            alias="DebugFundingTextBlock",
            description="Text block from which the funding entry was extracted. Intended to be used for offline analysis. DEPRECATED",
        ),
    ] = None
    """
    Text block from which the funding entry was extracted. Intended to be used for offline analysis. DEPRECATED
    """

    grant_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="GrantNumber"), pydantic.Field(alias="GrantNumber")
    ] = None
    recipient: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Recipient"),
        pydantic.Field(alias="Recipient", description="funding recipient"),
    ] = None
    """
    funding recipient
    """

    source_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="SourceText"),
        pydantic.Field(alias="SourceText", description="Original text for the funding acknowledgement"),
    ] = None
    """
    Original text for the funding acknowledgement
    """

    url_based_funding_source: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="UrlBasedFundingSource"),
        pydantic.Field(
            alias="UrlBasedFundingSource",
            description="Whether this funding info was added because this article was at the exclusive repository for this agency.",
        ),
    ] = None
    """
    Whether this funding info was added because this article was at the exclusive repository for this agency.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
