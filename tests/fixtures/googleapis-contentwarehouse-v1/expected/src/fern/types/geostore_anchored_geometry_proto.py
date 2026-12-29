

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GeostoreAnchoredGeometryProto(UniversalBaseModel):
    """
    A feature’s geometry that is populated from the 3D Geometry Store. Please see go/a3d-and-mapfacts for design details.
    """

    geometry_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="geometryId"),
        pydantic.Field(
            alias="geometryId",
            description="The ID to be used to fetch the feature’s geometry from the 3D Geometry Store.",
        ),
    ] = None
    """
    The ID to be used to fetch the feature’s geometry from the 3D Geometry Store.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
