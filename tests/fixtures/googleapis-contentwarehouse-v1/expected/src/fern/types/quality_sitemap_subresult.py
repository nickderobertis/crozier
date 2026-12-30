

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_sitemap_third_party_carousels_list_item_muppet_metadata import (
    QualitySitemapThirdPartyCarouselsListItemMuppetMetadata,
)


class QualitySitemapSubresult(UniversalBaseModel):
    """
    Information about a single sub-result.
    """

    docid: typing.Optional[str] = None
    item_metadata: typing_extensions.Annotated[
        typing.Optional[QualitySitemapThirdPartyCarouselsListItemMuppetMetadata],
        FieldMetadata(alias="itemMetadata"),
        pydantic.Field(alias="itemMetadata"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
