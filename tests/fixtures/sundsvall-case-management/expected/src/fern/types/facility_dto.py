

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .address_dto import AddressDto


class FacilityDto(UniversalBaseModel):
    """
    Facility model
    """

    facility_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="facilityType"),
        pydantic.Field(alias="facilityType", description="The type of facility"),
    ] = None
    """
    The type of facility
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the facility
    """

    address: typing.Optional[AddressDto] = pydantic.Field(default=None)
    """
    The facility address
    """

    facility_collection_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="facilityCollectionName"),
        pydantic.Field(alias="facilityCollectionName", description="The name on the sign."),
    ] = None
    """
    The name on the sign.
    """

    main_facility: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="mainFacility"),
        pydantic.Field(alias="mainFacility", description="Is it a main facility?"),
    ] = None
    """
    Is it a main facility?
    """

    extra_parameters: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]],
        FieldMetadata(alias="extraParameters"),
        pydantic.Field(alias="extraParameters", description="Extra parameters for the facility"),
    ] = None
    """
    Extra parameters for the facility
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
