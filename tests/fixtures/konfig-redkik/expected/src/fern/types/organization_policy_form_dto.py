

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .organization_policy_form_dto_booking_fee_type import OrganizationPolicyFormDtoBookingFeeType
from .organization_policy_form_dto_technology_fee_type import OrganizationPolicyFormDtoTechnologyFeeType


class OrganizationPolicyFormDto(UniversalBaseModel):
    policy_id: typing_extensions.Annotated[str, FieldMetadata(alias="policyId"), pydantic.Field(alias="policyId")]
    alias: typing.Optional[str] = None
    id: typing.Optional[str] = None
    booking_fee: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="bookingFee"), pydantic.Field(alias="bookingFee")
    ] = None
    booking_fee_type: typing_extensions.Annotated[
        typing.Optional[OrganizationPolicyFormDtoBookingFeeType],
        FieldMetadata(alias="bookingFeeType"),
        pydantic.Field(alias="bookingFeeType"),
    ] = None
    technology_fee: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="technologyFee"), pydantic.Field(alias="technologyFee")
    ] = None
    technology_fee_type: typing_extensions.Annotated[
        typing.Optional[OrganizationPolicyFormDtoTechnologyFeeType],
        FieldMetadata(alias="technologyFeeType"),
        pydantic.Field(alias="technologyFeeType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
