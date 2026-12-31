

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .gallery_card import GalleryCard
from .gallery_page_order import GalleryPageOrder


class GalleryPage(UniversalBaseModel):
    featured: typing.List[GalleryCard]
    has_more: bool
    items: typing.List[GalleryCard]
    next_cursor: typing.Optional[str] = None
    order: GalleryPageOrder = pydantic.Field()
    """
    The order of `items`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
