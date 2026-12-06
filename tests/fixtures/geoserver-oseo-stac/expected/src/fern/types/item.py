

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .bbox import Bbox
from .item_assets import ItemAssets
from .item_id import ItemId
from .item_properties import ItemProperties
from .item_type import ItemType
from .link import Link
from .stac_extensions import StacExtensions
from .stac_version import StacVersion


class Item(UniversalBaseModel):
    """
    A GeoJSON Feature augmented with foreign members that contain values relevant to a STAC entity
    """

    stac_version: StacVersion
    stac_extensions: typing.Optional[StacExtensions] = None
    id: ItemId
    bbox: Bbox
    geometry: "GeometryGeoJson"
    type: ItemType
    properties: ItemProperties
    links: typing.List[Link]
    assets: ItemAssets

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .geometry_geo_json import GeometryGeoJson
from .geometrycollection_geo_json import GeometrycollectionGeoJson

update_forward_refs(Item, GeometryGeoJson=GeometryGeoJson, GeometrycollectionGeoJson=GeometrycollectionGeoJson)
