

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .workspace_billing_json_value import WorkspaceBillingJsonValue


class WorkspaceBillingSeatStatus(UniversalBaseModel):
    is_seat_based: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isSeatBased"), pydantic.Field(alias="isSeatBased")
    ]
    seat_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="seatCount"), pydantic.Field(alias="seatCount")
    ] = None
    member_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="memberCount"), pydantic.Field(alias="memberCount")
    ]
    available_seats: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="availableSeats"), pydantic.Field(alias="availableSeats")
    ] = None
    can_add_member: typing_extensions.Annotated[
        bool, FieldMetadata(alias="canAddMember"), pydantic.Field(alias="canAddMember")
    ]
    price_per_seat: typing_extensions.Annotated[
        typing.Optional[WorkspaceBillingJsonValue],
        FieldMetadata(alias="pricePerSeat"),
        pydantic.Field(alias="pricePerSeat"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
