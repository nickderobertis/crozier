

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualitySitemapThirdPartyCarouselsListItemMuppetMetadata(UniversalBaseModel):
    """
    A set of metadata about a list item that is passed on to Muppet from indexing.
    """

    url_found_on_page: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="urlFoundOnPage"),
        pydantic.Field(alias="urlFoundOnPage", description="DEPRECATED. No longer populated, and not used anywhere."),
    ] = None
    """
    DEPRECATED. No longer populated, and not used anywhere.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
