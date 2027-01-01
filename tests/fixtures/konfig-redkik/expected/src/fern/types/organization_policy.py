

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .organization_policy_booking_fee_type import OrganizationPolicyBookingFeeType
from .organization_policy_technology_fee_type import OrganizationPolicyTechnologyFeeType


class OrganizationPolicy(UniversalBaseModel):
    id: typing.Optional[str] = None
    organization_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="organizationId"), pydantic.Field(alias="organizationId")
    ]
    policy_id: typing_extensions.Annotated[str, FieldMetadata(alias="policyId"), pydantic.Field(alias="policyId")]
    alias: str
    booking_fee: typing_extensions.Annotated[
        float, FieldMetadata(alias="bookingFee"), pydantic.Field(alias="bookingFee")
    ]
    booking_fee_type: typing_extensions.Annotated[
        OrganizationPolicyBookingFeeType,
        FieldMetadata(alias="bookingFeeType"),
        pydantic.Field(alias="bookingFeeType", description="Booking Fee type, PERCENT or FLAT_FEE"),
    ]
    """
    Booking Fee type, PERCENT or FLAT_FEE
    """

    technology_fee: typing_extensions.Annotated[
        float, FieldMetadata(alias="technologyFee"), pydantic.Field(alias="technologyFee")
    ]
    technology_fee_type: typing_extensions.Annotated[
        OrganizationPolicyTechnologyFeeType,
        FieldMetadata(alias="technologyFeeType"),
        pydantic.Field(alias="technologyFeeType", description="Technology Fee type, PERCENT or FLAT_FEE"),
    ]
    """
    Technology Fee type, PERCENT or FLAT_FEE
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
