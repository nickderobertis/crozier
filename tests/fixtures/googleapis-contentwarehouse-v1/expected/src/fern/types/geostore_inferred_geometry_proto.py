

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_geometry_composition import GeostoreGeometryComposition


class GeostoreInferredGeometryProto(UniversalBaseModel):
    """
    Inferred geometry defines the geometry of a feature as the union or exclusion of the geometry of other features. For instance, the geometry of a timezone can be specified as the union of all the countries it applies to. In this scenario, the timezone will can be considered a "composite feature", while the countries are its "composing features". A composite feature must have a bidirectional reference between itself and all its composing features. A composite feature refers to its composing features via `geometry_composition`, while the composing features must refer back to the composing feature via `defines_geometry_for`. See: go/inferred-geometry and go/geo-schema:composite-geometry-editor for more details.
    """

    defines_geometry_for: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFeatureIdProto]],
        FieldMetadata(alias="definesGeometryFor"),
        pydantic.Field(
            alias="definesGeometryFor", description="Features whose geometry depends on this feature's geometry."
        ),
    ] = None
    """
    Features whose geometry depends on this feature's geometry.
    """

    geometry_composition: typing_extensions.Annotated[
        typing.Optional[GeostoreGeometryComposition],
        FieldMetadata(alias="geometryComposition"),
        pydantic.Field(
            alias="geometryComposition",
            description='Features whose geometry defines the geometry of this feature (i.e. "composing features").',
        ),
    ] = None
    """
    Features whose geometry defines the geometry of this feature (i.e. "composing features").
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
