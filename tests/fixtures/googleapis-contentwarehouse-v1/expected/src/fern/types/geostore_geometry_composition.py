

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto


class GeostoreGeometryComposition(UniversalBaseModel):
    """
    Encapsulates all the features which, together, define the geometry of a feature. This happens by: 1. taking the union of all polygons of features referenced in includes_geometry_of 2. subtracting the polygons of all the features referenced in excludes_geometry_of
    """

    excludes_geometry_of: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFeatureIdProto]],
        FieldMetadata(alias="excludesGeometryOf"),
        pydantic.Field(
            alias="excludesGeometryOf",
            description="Features whose geometry to exclude while composing the geometry of this feature.",
        ),
    ] = None
    """
    Features whose geometry to exclude while composing the geometry of this feature.
    """

    includes_geometry_of: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFeatureIdProto]],
        FieldMetadata(alias="includesGeometryOf"),
        pydantic.Field(
            alias="includesGeometryOf",
            description="Features whose geometry to include while composing the geometry of this feature.",
        ),
    ] = None
    """
    Features whose geometry to include while composing the geometry of this feature.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
