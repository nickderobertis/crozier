

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_point_proto import GeostorePointProto


class GeostoreDisplayDataProto(UniversalBaseModel):
    """
    This holds data specific to rendering a POI on a map. It's derived from data already in MapFacts, e.g. containing features and the feature's point field. If empty, this proto should be ignored for rendering. See go/maps-render-alignment for motivation and more details.
    """

    display_location: typing_extensions.Annotated[
        typing.Optional[GeostorePointProto],
        FieldMetadata(alias="displayLocation"),
        pydantic.Field(alias="displayLocation", description="The location where this feature should be rendered."),
    ] = None
    """
    The location where this feature should be rendered.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
