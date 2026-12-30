

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lead_created_event_data_customer_discount import LeadCreatedEventDataCustomerDiscount
from .lead_created_event_data_customer_link import LeadCreatedEventDataCustomerLink
from .lead_created_event_data_customer_partner import LeadCreatedEventDataCustomerPartner


class LeadCreatedEventDataCustomer(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    The unique identifier of the customer in Dub.
    """

    external_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="externalId"),
        pydantic.Field(alias="externalId", description="Unique identifier for the customer in the client's app."),
    ]
    """
    Unique identifier for the customer in the client's app.
    """

    name: str = pydantic.Field()
    """
    Name of the customer.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Email of the customer.
    """

    avatar: typing.Optional[str] = pydantic.Field(default=None)
    """
    Avatar URL of the customer.
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    Country of the customer.
    """

    created_at: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="The date the customer was created."),
    ]
    """
    The date the customer was created.
    """

    link: typing.Optional[LeadCreatedEventDataCustomerLink] = None
    partner: typing.Optional[LeadCreatedEventDataCustomerPartner] = None
    discount: typing.Optional[LeadCreatedEventDataCustomerDiscount] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
