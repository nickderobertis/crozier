

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ocean_doc_tag_book_specific_numbering_range import OceanDocTagBookSpecificNumberingRange


class OceanDocTagBookSpecific(UniversalBaseModel):
    """
    Book specific fields.
    """

    aux_bibkeys: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="auxBibkeys"),
        pydantic.Field(
            alias="auxBibkeys",
            description="These are other bibkeys for this book beside the url_key, which is the primary key. For example, a book may have ISBN, OCLC num etc. In that case ISBN is the url_key and the OCLC number is the auxillary bibkey. The aux_bibkeys should have the same form as the url_key",
        ),
    ] = None
    """
    These are other bibkeys for this book beside the url_key, which is the primary key. For example, a book may have ISBN, OCLC num etc. In that case ISBN is the url_key and the OCLC number is the auxillary bibkey. The aux_bibkeys should have the same form as the url_key
    """

    imprint: typing.Optional[str] = None
    num_rating_half_stars: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numRatingHalfStars"), pydantic.Field(alias="numRatingHalfStars")
    ] = None
    numberingrange: typing.Optional[typing.List[OceanDocTagBookSpecificNumberingRange]] = None
    partner_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="partnerId"),
        pydantic.Field(alias="partnerId", description="publisher id, if available"),
    ] = None
    """
    publisher id, if available
    """

    product_edition_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="productEditionNumber"),
        pydantic.Field(
            alias="productEditionNumber",
            description="Set if the book is one of several editions or versions. Used by OFE to show numbered editions. The value is copied from clustering information. See also ocean/metadata/proto/bibdata_components.proto The value there is from metadata records by ocean/metadata/parsing/parse_utils.cc, and is a 1-based value.",
        ),
    ] = None
    """
    Set if the book is one of several editions or versions. Used by OFE to show numbered editions. The value is copied from clustering information. See also ocean/metadata/proto/bibdata_components.proto The value there is from metadata records by ocean/metadata/parsing/parse_utils.cc, and is a 1-based value.
    """

    publication_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="publicationDate"),
        pydantic.Field(alias="publicationDate", description="In the format yyyy.mm.dd, or possibly just yyyy."),
    ] = None
    """
    In the format yyyy.mm.dd, or possibly just yyyy.
    """

    publisher_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publisherName"), pydantic.Field(alias="publisherName")
    ] = None
    subject: typing.Optional[str] = pydantic.Field(default=None)
    """
    Subject (from Bisac)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
