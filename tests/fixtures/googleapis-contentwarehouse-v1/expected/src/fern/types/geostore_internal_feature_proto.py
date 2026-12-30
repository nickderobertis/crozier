

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_rights_status_proto import GeostoreRightsStatusProto
from .geostore_trust_signals_proto import GeostoreTrustSignalsProto


class GeostoreInternalFeatureProto(UniversalBaseModel):
    """
    Main proto for all internal fields to be stored at the feature level.
    """

    polygon_shape_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="polygonShapeId"),
        pydantic.Field(
            alias="polygonShapeId",
            description="A unique identifier for this feature's polygon data which is being held externally in Shapestore (see go/shapestore).",
        ),
    ] = None
    """
    A unique identifier for this feature's polygon data which is being held externally in Shapestore (see go/shapestore).
    """

    rest_of_world_polygon_shape_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="restOfWorldPolygonShapeId"),
        pydantic.Field(
            alias="restOfWorldPolygonShapeId",
            description="A unique identifier for this feature's rest-of-world view polygon data which is being held externally in Shapestore (see go/shapestore). This is part of the feature's geopolitical geometry.",
        ),
    ] = None
    """
    A unique identifier for this feature's rest-of-world view polygon data which is being held externally in Shapestore (see go/shapestore). This is part of the feature's geopolitical geometry.
    """

    rights_status: typing_extensions.Annotated[
        typing.Optional[GeostoreRightsStatusProto],
        FieldMetadata(alias="rightsStatus"),
        pydantic.Field(
            alias="rightsStatus",
            description="Per-field rights for this feature. See http://g3doc/geostore/g3doc/developers-guide/inputs/rights-tracking for more information.",
        ),
    ] = None
    """
    Per-field rights for this feature. See http://g3doc/geostore/g3doc/developers-guide/inputs/rights-tracking for more information.
    """

    self_polygon_shape_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="selfPolygonShapeId"),
        pydantic.Field(
            alias="selfPolygonShapeId",
            description="A unique identifier for this feature's self view polygon data which is being held externally in Shapestore (see go/shapestore). This is part of the feature's geopolitical geometry.",
        ),
    ] = None
    """
    A unique identifier for this feature's self view polygon data which is being held externally in Shapestore (see go/shapestore). This is part of the feature's geopolitical geometry.
    """

    trust: typing.Optional[GeostoreTrustSignalsProto] = pydantic.Field(default=None)
    """
    Trust signals/annotations for the feature. In an input feature, these signals are computed at the beginning of the pipeline and are immutable during the processing. In output features, this proto may define the rules/criteria that a newer edit should meet, in order to be applied.
    """

    water_removed_polygon_shape_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="waterRemovedPolygonShapeId"),
        pydantic.Field(
            alias="waterRemovedPolygonShapeId",
            description="A unique identifier for this feature's water-removed polygon data which is being held externally in Shapestore (see go/shapestore).",
        ),
    ] = None
    """
    A unique identifier for this feature's water-removed polygon data which is being held externally in Shapestore (see go/shapestore).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
