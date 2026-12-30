

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AppsPeopleOzExternalMergedpeopleapiCustomerInfo(UniversalBaseModel):
    """
    Contains customer data for profile owner proxied from D3.
    """

    customer_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="customerId"),
        pydantic.Field(
            alias="customerId",
            description="DEPRECATED. Use obfuscated_customer_id instead. If result has a GSuite Customer ID, this field will continue to be populated with -1 to indicate the presence of a value for backwards compatibility with clients in the wild. See b/144596193.",
        ),
    ] = None
    """
    DEPRECATED. Use obfuscated_customer_id instead. If result has a GSuite Customer ID, this field will continue to be populated with -1 to indicate the presence of a value for backwards compatibility with clients in the wild. See b/144596193.
    """

    customer_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="customerName"),
        pydantic.Field(alias="customerName", description="Customer organization name for dasher user."),
    ] = None
    """
    Customer organization name for dasher user.
    """

    obfuscated_customer_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="obfuscatedCustomerId"),
        pydantic.Field(
            alias="obfuscatedCustomerId",
            description="Obfuscated FlexOrgs customer ID for Dasher user. See cs/symbol:CustomerIdObfuscator.",
        ),
    ] = None
    """
    Obfuscated FlexOrgs customer ID for Dasher user. See cs/symbol:CustomerIdObfuscator.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
