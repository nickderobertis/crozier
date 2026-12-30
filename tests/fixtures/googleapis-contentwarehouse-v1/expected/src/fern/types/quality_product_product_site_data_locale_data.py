

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityProductProductSiteDataLocaleData(UniversalBaseModel):
    """
    Data for one locale.
    """

    boost_factor: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="boostFactor"),
        pydantic.Field(alias="boostFactor", description="Site boosting multiplier."),
    ] = None
    """
    Site boosting multiplier.
    """

    gobi_site: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="gobiSite"),
        pydantic.Field(
            alias="gobiSite",
            description="Whether this is a gobi site, ie, a site from a gobi domain that should be boosted for a category query with this gobi domain. For example, amazon.com is a gobi store domain for category query [hdtv] but some sites (like askville.amazon.com) from amazon.com should not be boosted.",
        ),
    ] = None
    """
    Whether this is a gobi site, ie, a site from a gobi domain that should be boosted for a category query with this gobi domain. For example, amazon.com is a gobi store domain for category query [hdtv] but some sites (like askville.amazon.com) from amazon.com should not be boosted.
    """

    locale: typing.Optional[str] = pydantic.Field(default=None)
    """
    Locale for this data.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
