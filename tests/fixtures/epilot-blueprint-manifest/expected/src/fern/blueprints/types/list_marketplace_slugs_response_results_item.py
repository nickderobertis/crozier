

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ListMarketplaceSlugsResponseResultsItem(UniversalBaseModel):
    slug: typing.Optional[str] = pydantic.Field(default=None)
    """
    The installation slug identifier for the blueprint (used for publishing).
    """

    marketplace_slug: typing.Optional[str] = pydantic.Field(default=None)
    """
    The marketplace page slug for the Webflow CMS item (used for display).
    """

    version: typing.Optional[str] = None
    name: typing.Optional[str] = None
    installation_link: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
