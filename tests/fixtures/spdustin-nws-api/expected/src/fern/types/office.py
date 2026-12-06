

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .json_ld_context import JsonLdContext
from .office_address import OfficeAddress
from .office_type import OfficeType


class Office(UniversalBaseModel):
    context: typing_extensions.Annotated[
        typing.Optional[JsonLdContext], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ] = None
    type: typing_extensions.Annotated[
        typing.Optional[OfficeType], FieldMetadata(alias="@type"), pydantic.Field(alias="@type")
    ] = None
    id: typing_extensions.Annotated[typing.Optional[str], FieldMetadata(alias="@id"), pydantic.Field(alias="@id")] = (
        None
    )
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    address: typing.Optional[OfficeAddress] = None
    telephone: typing.Optional[str] = None
    fax_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="faxNumber"), pydantic.Field(alias="faxNumber")
    ] = None
    email: typing.Optional[str] = None
    same_as: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sameAs"), pydantic.Field(alias="sameAs")
    ] = None
    nws_region: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="nwsRegion"), pydantic.Field(alias="nwsRegion")
    ] = None
    parent_organization: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="parentOrganization"), pydantic.Field(alias="parentOrganization")
    ] = None
    responsible_counties: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="responsibleCounties"),
        pydantic.Field(alias="responsibleCounties"),
    ] = None
    responsible_forecast_zones: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="responsibleForecastZones"),
        pydantic.Field(alias="responsibleForecastZones"),
    ] = None
    responsible_fire_zones: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="responsibleFireZones"),
        pydantic.Field(alias="responsibleFireZones"),
    ] = None
    approved_observation_stations: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="approvedObservationStations"),
        pydantic.Field(alias="approvedObservationStations"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
