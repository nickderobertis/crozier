

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_transit_station_proto_transit_agency_association_proto import (
    GeostoreTransitStationProtoTransitAgencyAssociationProto,
)


class GeostoreTransitStationProto(UniversalBaseModel):
    """
    Encapsulates information related to an individual transit station.
    """

    agency_associations: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreTransitStationProtoTransitAgencyAssociationProto]],
        FieldMetadata(alias="agencyAssociations"),
        pydantic.Field(
            alias="agencyAssociations",
            description="All the transit agencies which service this station. A station can be serviced by multiple stations. There may only be one agency association per transit agency. See go/transit-agency-relation-migration for more details.",
        ),
    ] = None
    """
    All the transit agencies which service this station. A station can be serviced by multiple stations. There may only be one agency association per transit agency. See go/transit-agency-relation-migration for more details.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
