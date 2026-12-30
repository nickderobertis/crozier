

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .customer_address_model import CustomerAddressModel


class CustomerModel(UniversalBaseModel):
    """
    Data transfer object (DTO) representing a Customer.
    Used by the application and presentation layers to expose Aggregate to clients.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gets or sets the unique identifier of the customer.
    """

    first_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="firstName"),
        pydantic.Field(alias="firstName", description="Gets or sets the customer's first name."),
    ] = None
    """
    Gets or sets the customer's first name.
    """

    last_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastName"),
        pydantic.Field(alias="lastName", description="Gets or sets the customer's last name."),
    ] = None
    """
    Gets or sets the customer's last name.
    """

    number: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gets or sets the customer number in format CUS-YYYY-NNNNNN (e.g., CUS-2024-100000).
    This is a system-generated sequential identifier unique per year.
    """

    date_of_birth: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="dateOfBirth"),
        pydantic.Field(alias="dateOfBirth", description="Gets or sets the date of birth of the customer (optional)."),
    ] = None
    """
    Gets or sets the date of birth of the customer (optional).
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gets or sets the customer's email address.
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gets or sets the current status of the customer as a string value.
    Valid values: "Lead", "Active", "Retired". See CustomerStatus enumeration for valid values.
    """

    concurrency_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="concurrencyVersion"),
        pydantic.Field(
            alias="concurrencyVersion",
            description="Gets or sets the concurrency version token (as a string Guid).\r\nUsed for optimistic concurrency control to prevent conflicting updates.\r\nMust be provided when updating to ensure the entity hasn't been modified by another operation.",
        ),
    ] = None
    """
    Gets or sets the concurrency version token (as a string Guid).
    Used for optimistic concurrency control to prevent conflicting updates.
    Must be provided when updating to ensure the entity hasn't been modified by another operation.
    """

    addresses: typing.Optional[typing.List[CustomerAddressModel]] = pydantic.Field(default=None)
    """
    Gets or sets the collection of addresses associated with this customer.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
