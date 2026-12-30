

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ocean_volume_access_rights import OceanVolumeAccessRights
from .ocean_volume_display_details import OceanVolumeDisplayDetails
from .ocean_volume_imprint_vertical_type import OceanVolumeImprintVerticalType


class OceanVolumeImprint(UniversalBaseModel):
    """
    Commercial information for a volume (data from the Imprint PublishersVolumeInfo table in the db). An imprint is a subdivision of a publisher (for example, Bantam Books is an imprint of Randon House), or can even be just a grouping of volumes with common commercial attributes.
    """

    access_rights: typing_extensions.Annotated[
        typing.Optional[OceanVolumeAccessRights],
        FieldMetadata(alias="accessRights"),
        pydantic.Field(
            alias="accessRights",
            description='These capture "commercial" contract related access rights provided by partners for a volume.',
        ),
    ] = None
    """
    These capture "commercial" contract related access rights provided by partners for a volume.
    """

    ads_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="adsId"),
        pydantic.Field(alias="adsId", description="Id used in the google ads system"),
    ] = None
    """
    Id used in the google ads system
    """

    allow_adding_frontmatter_to_preview: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowAddingFrontmatterToPreview"),
        pydantic.Field(
            alias="allowAddingFrontmatterToPreview",
            description="Are we allowed to add all the front matter to the preview in addition to the preview amount that is from percent_book_shown?",
        ),
    ] = None
    """
    Are we allowed to add all the front matter to the preview in addition to the preview amount that is from percent_book_shown?
    """

    allow_continuous_browse: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowContinuousBrowse"),
        pydantic.Field(
            alias="allowContinuousBrowse",
            description="By default, we allow continuous browse. PFE provides a means for partners to opt out entirely or just specific books. This will be deprecated once UpdateVolumesReqHandler returns VolumeViewability.",
        ),
    ] = None
    """
    By default, we allow continuous browse. PFE provides a means for partners to opt out entirely or just specific books. This will be deprecated once UpdateVolumesReqHandler returns VolumeViewability.
    """

    allow_retail_syndication: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowRetailSyndication"),
        pydantic.Field(
            alias="allowRetailSyndication",
            description="By default, we allow retailer syndication. PFE provides a means for partner to opt out. This will be deprecated once UpdateVolumesReqHandler returns VolumeViewability.",
        ),
    ] = None
    """
    By default, we allow retailer syndication. PFE provides a means for partner to opt out. This will be deprecated once UpdateVolumesReqHandler returns VolumeViewability.
    """

    author: typing.Optional[str] = pydantic.Field(default=None)
    """
    Beware: the author strings are not in fixed format..these can be comma separated or 'and' separated or have extra terms like 'et al' and sometimes have weird ones like 'no author' as these are fed in via a somewhat flexible free text tool.
    """

    bibkey: typing.Optional[str] = pydantic.Field(default=None)
    """
    Commercial info comes with book identifiers like ISBN(or some bibkey), Title, Author. Passing these along as well with the commercials for better book identification/link up with rights.
    """

    buy_the_book_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="buyTheBookText"),
        pydantic.Field(alias="buyTheBookText", description="Text to display in the buy-the-book blurb"),
    ] = None
    """
    Text to display in the buy-the-book blurb
    """

    buy_the_book_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="buyTheBookUrl"),
        pydantic.Field(
            alias="buyTheBookUrl",
            description="ISBN/ISSN-parameterized URL to the imprint's site for buying a book. For ISBN-parameterized links, the ISBN value will be substituted in the cannonical 13-digit form.",
        ),
    ] = None
    """
    ISBN/ISSN-parameterized URL to the imprint's site for buying a book. For ISBN-parameterized links, the ISBN value will be substituted in the cannonical 13-digit form.
    """

    can_download_epub: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canDownloadEpub"),
        pydantic.Field(
            alias="canDownloadEpub",
            description="iff true volume is available as Google Edition. This will be deprecated once UpdateVolumesReqHandler returns VolumeViewability.",
        ),
    ] = None
    """
    iff true volume is available as Google Edition. This will be deprecated once UpdateVolumesReqHandler returns VolumeViewability.
    """

    can_download_pdf: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canDownloadPdf"),
        pydantic.Field(
            alias="canDownloadPdf",
            description="iff true and VIEW_TYPE=FULL_VIEW, then we will allow PDF download This will be deprecated once UpdateVolumesReqHandler returns VolumeViewability.",
        ),
    ] = None
    """
    iff true and VIEW_TYPE=FULL_VIEW, then we will allow PDF download This will be deprecated once UpdateVolumesReqHandler returns VolumeViewability.
    """

    can_show_library_links: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canShowLibraryLinks"),
        pydantic.Field(
            alias="canShowLibraryLinks",
            description="Whether to show library links for the books in this imprint. This will be deprecated once UpdateVolumesReqHandler returns VolumeViewability.",
        ),
    ] = None
    """
    Whether to show library links for the books in this imprint. This will be deprecated once UpdateVolumesReqHandler returns VolumeViewability.
    """

    can_use_metadata_cover: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canUseMetadataCover"),
        pydantic.Field(
            alias="canUseMetadataCover",
            description="It should be OK to use metadata covers normally, but we allow publishers to explicitly disallow them. This will be deprecated once UpdateVolumesReqHandler returns VolumeViewability.",
        ),
    ] = None
    """
    It should be OK to use metadata covers normally, but we allow publishers to explicitly disallow them. This will be deprecated once UpdateVolumesReqHandler returns VolumeViewability.
    """

    disable_other_buy_the_book_links: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="disableOtherBuyTheBookLinks"),
        pydantic.Field(
            alias="disableOtherBuyTheBookLinks",
            description="Whether to disable other btb links for the books in this imprint. Show only btb link from this partner and remove everything else.",
        ),
    ] = None
    """
    Whether to disable other btb links for the books in this imprint. Show only btb link from this partner and remove everything else.
    """

    display_details: typing_extensions.Annotated[
        typing.Optional[OceanVolumeDisplayDetails],
        FieldMetadata(alias="displayDetails"),
        pydantic.Field(
            alias="displayDetails",
            description="Volume display specific attributes are kept in display_details This will be deprecated once UpdateVolumesReqHandler returns VolumeViewability.",
        ),
    ] = None
    """
    Volume display specific attributes are kept in display_details This will be deprecated once UpdateVolumesReqHandler returns VolumeViewability.
    """

    ge_bibkey: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="geBibkey"),
        pydantic.Field(
            alias="geBibkey",
            description="The ISBN supplied by publisher (or Google) for the Google Edition e-book. One day it should be an attribute of the tome cluster.",
        ),
    ] = None
    """
    The ISBN supplied by publisher (or Google) for the Google Edition e-book. One day it should be an attribute of the tome cluster.
    """

    imprint_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="imprintId"),
        pydantic.Field(alias="imprintId", description="The imprint id from the ocean devel db for this imprint."),
    ] = None
    """
    The imprint id from the ocean devel db for this imprint.
    """

    imprint_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="imprintName"), pydantic.Field(alias="imprintName")
    ] = None
    imprint_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="imprintUrl"),
        pydantic.Field(
            alias="imprintUrl", description="URL to the imprint's website, to go to upon a click on the logo"
        ),
    ] = None
    """
    URL to the imprint's website, to go to upon a click on the logo
    """

    logo_height: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="logoHeight"), pydantic.Field(alias="logoHeight")
    ] = None
    logo_location: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="logoLocation"),
        pydantic.Field(alias="logoLocation", description="URL/location for the imprint's logo to display"),
    ] = None
    """
    URL/location for the imprint's logo to display
    """

    logo_width: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="logoWidth"),
        pydantic.Field(alias="logoWidth", description="The logo image's geometry"),
    ] = None
    """
    The logo image's geometry
    """

    percent_book_shown: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="percentBookShown"),
        pydantic.Field(
            alias="percentBookShown",
            description="Percentage of book we are allowed to display This will be deprecated once UpdateVolumesReqHandler returns VolumeViewability.",
        ),
    ] = None
    """
    Percentage of book we are allowed to display This will be deprecated once UpdateVolumesReqHandler returns VolumeViewability.
    """

    promotional_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="promotionalText"), pydantic.Field(alias="promotionalText")
    ] = None
    promotional_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="promotionalUrl"),
        pydantic.Field(
            alias="promotionalUrl",
            description="We may allow imprints to run promotional campaigns. The following fields capture the blurb to display and the URL (ISBN-parameterized) link to provide.",
        ),
    ] = None
    """
    We may allow imprints to run promotional campaigns. The following fields capture the blurb to display and the URL (ISBN-parameterized) link to provide.
    """

    published_imprint_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="publishedImprintName"),
        pydantic.Field(
            alias="publishedImprintName",
            description="Sometimes the Publisher/Imprint Name the book is published under is different from the current name and we may have this information.",
        ),
    ] = None
    """
    Sometimes the Publisher/Imprint Name the book is published under is different from the current name and we may have this information.
    """

    pvi_rowid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="pviRowid"),
        pydantic.Field(alias="pviRowid", description="Need a unique identifier for PFE records, using PVI ID"),
    ] = None
    """
    Need a unique identifier for PFE records, using PVI ID
    """

    title: typing.Optional[str] = None
    use_bibdata: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="useBibdata"),
        pydantic.Field(
            alias="useBibdata",
            description="Some records are deactivated, suppressed or excluded; we still want to hear about them, but we aren't going to be using their bibdata",
        ),
    ] = None
    """
    Some records are deactivated, suppressed or excluded; we still want to hear about them, but we aren't going to be using their bibdata
    """

    vertical_type: typing_extensions.Annotated[
        typing.Optional[OceanVolumeImprintVerticalType],
        FieldMetadata(alias="verticalType"),
        pydantic.Field(alias="verticalType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
