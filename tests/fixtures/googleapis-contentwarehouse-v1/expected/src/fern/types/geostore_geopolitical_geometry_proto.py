

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_polygon_proto import GeostorePolygonProto


class GeostoreGeopoliticalGeometryProto(UniversalBaseModel):
    """
    Geopolitical (unsimplified) polygons for a feature for different geopolitical use cases. See go/unsimplified-poly.
    """

    rest_of_world_polygon: typing_extensions.Annotated[
        typing.Optional[GeostorePolygonProto],
        FieldMetadata(alias="restOfWorldPolygon"),
        pydantic.Field(
            alias="restOfWorldPolygon",
            description="The unsimplified, water-subtracted polygon representing the feature's geometry as viewed by the rest of the world, which may differ from its default polygon, for example by excluding certain regions.",
        ),
    ] = None
    """
    The unsimplified, water-subtracted polygon representing the feature's geometry as viewed by the rest of the world, which may differ from its default polygon, for example by excluding certain regions.
    """

    self_polygon: typing_extensions.Annotated[
        typing.Optional[GeostorePolygonProto],
        FieldMetadata(alias="selfPolygon"),
        pydantic.Field(
            alias="selfPolygon",
            description="The unsimplified, water-subtracted polygon representing the feature's geometry as viewed by the country that administers it, which may differ from its default polygon, for example by including disputed areas.",
        ),
    ] = None
    """
    The unsimplified, water-subtracted polygon representing the feature's geometry as viewed by the country that administers it, which may differ from its default polygon, for example by including disputed areas.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
