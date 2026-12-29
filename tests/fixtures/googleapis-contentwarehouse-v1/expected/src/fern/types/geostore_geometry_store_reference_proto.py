

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_city_json_proto import GeostoreCityJsonProto


class GeostoreGeometryStoreReferenceProto(UniversalBaseModel):
    """
    A Geometry Store ID and, in some contexts, geometry materialized from the record associated with that ID.
    """

    footprint: typing.Optional[str] = pydantic.Field(default=None)
    """
    Geometry (in STGeography format) materialized from the footprint field of the Geometry Store record associated with the geometry_id referenced above.
    """

    geometry: typing.Optional[GeostoreCityJsonProto] = pydantic.Field(default=None)
    """
    Geometry materialized from the full_fidelity_proto field of the Geometry Store record associated with the geometry_id referenced above.
    """

    geometry_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="geometryId"),
        pydantic.Field(alias="geometryId", description="The ID of a record in the Geometry Store."),
    ] = None
    """
    The ID of a record in the Geometry Store.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
