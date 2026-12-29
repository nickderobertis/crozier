

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .clients_list_response_data_items_item_client_type import ClientsListResponseDataItemsItemClientType


class ClientsListResponseDataItemsItem(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier of the client
    """

    email: str = pydantic.Field()
    """
    Email address of the client
    """

    first_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="firstName"), pydantic.Field(alias="firstName", description="First name of the client")
    ]
    """
    First name of the client
    """

    last_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="lastName"), pydantic.Field(alias="lastName", description="Last name of the client")
    ]
    """
    Last name of the client
    """

    phone: typing.Optional[str] = pydantic.Field(default=None)
    """
    Phone number of the client (optional)
    """

    client_type: typing_extensions.Annotated[
        ClientsListResponseDataItemsItemClientType,
        FieldMetadata(alias="clientType"),
        pydantic.Field(
            alias="clientType", description="Type of client: particulier (individual) or professionnel (business)"
        ),
    ]
    """
    Type of client: particulier (individual) or professionnel (business)
    """

    company_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="companyName"),
        pydantic.Field(alias="companyName", description="Company name (required if clientType is professionnel)"),
    ] = None
    """
    Company name (required if clientType is professionnel)
    """

    siren: typing.Optional[str] = pydantic.Field(default=None)
    """
    SIREN number for French businesses (optional)
    """

    tva_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tvaNumber"),
        pydantic.Field(alias="tvaNumber", description="VAT/TVA number (optional)"),
    ] = None
    """
    VAT/TVA number (optional)
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    Country (optional)
    """

    street: typing.Optional[str] = pydantic.Field(default=None)
    """
    Street address (optional)
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    City (optional)
    """

    postal_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="postalCode"),
        pydantic.Field(alias="postalCode", description="Postal code (optional)"),
    ] = None
    """
    Postal code (optional)
    """

    is_archived: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isArchived"),
        pydantic.Field(alias="isArchived", description="Whether the client is archived"),
    ]
    """
    Whether the client is archived
    """

    created_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="Creation date and time (ISO 8601 format)"),
    ]
    """
    Creation date and time (ISO 8601 format)
    """

    updated_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt", description="Last update date and time (ISO 8601 format)"),
    ]
    """
    Last update date and time (ISO 8601 format)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
