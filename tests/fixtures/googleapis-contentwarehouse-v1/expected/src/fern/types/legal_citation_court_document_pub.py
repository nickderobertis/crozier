

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LegalCitationCourtDocumentPub(UniversalBaseModel):
    page: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Page"), pydantic.Field(alias="Page", description="Page number")
    ] = None
    """
    Page number
    """

    paragraph: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Paragraph"),
        pydantic.Field(alias="Paragraph", description="Paragraph number"),
    ] = None
    """
    Paragraph number
    """

    reporter: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Reporter"),
        pydantic.Field(
            alias="Reporter",
            description="The publisher of the opinion. For example, 'U.S.' - United States Reports 'S. Ct.' - Supreme Court Reporter 'L. Ed. 2d' - Lawyers Edition Second Series",
        ),
    ] = None
    """
    The publisher of the opinion. For example, 'U.S.' - United States Reports 'S. Ct.' - Supreme Court Reporter 'L. Ed. 2d' - Lawyers Edition Second Series
    """

    volume: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Volume"),
        pydantic.Field(
            alias="Volume",
            description="For documents published by a court reporter. Vendor/Media neutral citations will probably not have this.",
        ),
    ] = None
    """
    For documents published by a court reporter. Vendor/Media neutral citations will probably not have this.
    """

    year: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Year"),
        pydantic.Field(
            alias="Year",
            description="This is the publication year. In many citations, there is one year listed and it is typically the year the opinion was handed down. For example: Roe v. Wade, 410 U.S. 113 (1973) Occasionally, the publication year of the reporter is included. This happens typically when the law reporter volume numbers are numbered within a calendar year. For example, Swiss Bank Corp. v. Air Canada, [1988] 1 F.C. 71. It some (most?) areas, publication date is denoted by [] while opinion date is denoted by ().",
        ),
    ] = None
    """
    This is the publication year. In many citations, there is one year listed and it is typically the year the opinion was handed down. For example: Roe v. Wade, 410 U.S. 113 (1973) Occasionally, the publication year of the reporter is included. This happens typically when the law reporter volume numbers are numbered within a calendar year. For example, Swiss Bank Corp. v. Air Canada, [1988] 1 F.C. 71. It some (most?) areas, publication date is denoted by [] while opinion date is denoted by ().
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
