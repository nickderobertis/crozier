

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .item import Item
from .item_collection_context import ItemCollectionContext
from .item_collection_links import ItemCollectionLinks
from .item_collection_type import ItemCollectionType


class ItemCollection(UniversalBaseModel):
    """
    A GeoJSON FeatureCollection augmented with foreign members that contain values relevant to a STAC entity
    """

    type: ItemCollectionType
    features: typing.List[Item]
    links: typing.Optional[ItemCollectionLinks] = None
    context: typing.Optional[ItemCollectionContext] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(ItemCollection)
