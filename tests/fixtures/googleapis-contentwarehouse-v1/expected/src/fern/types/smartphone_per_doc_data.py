

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SmartphonePerDocData(UniversalBaseModel):
    """
    This message is used for storing smartphone related information. Note: MobilePerDocData is a similar message, but it's for lowend mobile.
    """

    deprecated_desktop_canonical_docid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DEPRECATEDDesktopCanonicalDocid"),
        pydantic.Field(
            alias="DEPRECATEDDesktopCanonicalDocid",
            description="If set, this page is a smartphone dup, a page serving equivalent contents as another URL (desktop canonical), but in smartphone-optimized style. This field holds the docid of the desktop canonical.",
        ),
    ] = None
    """
    If set, this page is a smartphone dup, a page serving equivalent contents as another URL (desktop canonical), but in smartphone-optimized style. This field holds the docid of the desktop canonical.
    """

    deprecated_mobile_homepage_docid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DEPRECATEDMobileHomepageDocid"),
        pydantic.Field(
            alias="DEPRECATEDMobileHomepageDocid",
            description="Mobile URL for homepages, predicted by the URL rewrite rules. See go/mobile-homepage-prediction.",
        ),
    ] = None
    """
    Mobile URL for homepages, predicted by the URL rewrite rules. See go/mobile-homepage-prediction.
    """

    ads_density_interstitial_violation_strength: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="adsDensityInterstitialViolationStrength"),
        pydantic.Field(
            alias="adsDensityInterstitialViolationStrength",
            description="Indicates if the page is violating mobile ads density interstitial policy and the violation strength. See go/interstitials-for-ads and http://ariane/268642 for details. To save indexing space, we convert the double values in [0.0, 1.0] to intergers in range [0, 1000] by using floor(value * 1000).",
        ),
    ] = None
    """
    Indicates if the page is violating mobile ads density interstitial policy and the violation strength. See go/interstitials-for-ads and http://ariane/268642 for details. To save indexing space, we convert the double values in [0.0, 1.0] to intergers in range [0, 1000] by using floor(value * 1000).
    """

    is_error_page: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isErrorPage"),
        pydantic.Field(
            alias="isErrorPage",
            description="Indicates if the page serves error to smartphone crawler. go/ramsey-sp404demotion",
        ),
    ] = None
    """
    Indicates if the page serves error to smartphone crawler. go/ramsey-sp404demotion
    """

    is_n1redirect: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isN1Redirect"),
        pydantic.Field(
            alias="isN1Redirect", description="Indicates if the page has mobile N-1 redirection. go/ramsey-n1demotion"
        ),
    ] = None
    """
    Indicates if the page has mobile N-1 redirection. go/ramsey-n1demotion
    """

    is_smartphone_optimized: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSmartphoneOptimized"),
        pydantic.Field(
            alias="isSmartphoneOptimized",
            description='Indicates if the page is rendered in a friendly manner on smartphones. We use this field as tri-state: "unset" means the rendering result classification is not available, and "set as false" means that the page is rendered in unfriendly manner on smartphones. See also go/modena-ranking.',
        ),
    ] = None
    """
    Indicates if the page is rendered in a friendly manner on smartphones. We use this field as tri-state: "unset" means the rendering result classification is not available, and "set as false" means that the page is rendered in unfriendly manner on smartphones. See also go/modena-ranking.
    """

    is_web_error_mobile_content: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isWebErrorMobileContent"),
        pydantic.Field(
            alias="isWebErrorMobileContent",
            description="Indicates if the current URL serves error page to desktop crawler and non error page to smartphone crawler.",
        ),
    ] = None
    """
    Indicates if the current URL serves error page to desktop crawler and non error page to smartphone crawler.
    """

    maximum_flash_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maximumFlashRatio"),
        pydantic.Field(
            alias="maximumFlashRatio", description="The ratio of the area of the largest Flash to the render area."
        ),
    ] = None
    """
    The ratio of the area of the largest Flash to the render area.
    """

    violates_mobile_interstitial_policy: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="violatesMobileInterstitialPolicy"),
        pydantic.Field(
            alias="violatesMobileInterstitialPolicy",
            description="Indicates if the page is violating mobile interstitial policy and should be demoted. See go/interstitials-ranking-dd for details.",
        ),
    ] = None
    """
    Indicates if the page is violating mobile interstitial policy and should be demoted. See go/interstitials-ranking-dd for details.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
