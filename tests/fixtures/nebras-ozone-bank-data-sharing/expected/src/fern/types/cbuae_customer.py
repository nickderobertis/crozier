

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cbuae_customer_customer_category import CbuaeCustomerCustomerCategory
from .cbuae_verified_claim import CbuaeVerifiedClaim


class CbuaeCustomer(UniversalBaseModel):
    """
    Party Identity Assurance (Response) Schema
    Based on the [OpenID Connect for Identity Assurance 1.0 Specification](https://openid.net/specs/openid-connect-4-identity-assurance-1_0.html)
    """

    id: str = pydantic.Field()
    """
    A unique and immutable identifier used to identify the customer resource. This identifier has no meaning to the account owner.
    """

    number: typing.Optional[str] = pydantic.Field(default=None)
    """
    Number assigned by an agent to identify its customer.
    """

    customer_category: typing_extensions.Annotated[
        CbuaeCustomerCustomerCategory,
        FieldMetadata(alias="customerCategory"),
        pydantic.Field(alias="customerCategory", description="Category of Party"),
    ]
    """
    Category of Party
    """

    verified_claims: typing_extensions.Annotated[
        typing.List[CbuaeVerifiedClaim],
        FieldMetadata(alias="verifiedClaims"),
        pydantic.Field(
            alias="verifiedClaims",
            description="Container object containing entries for the trust framework and the evidence used to verify the claims",
        ),
    ]
    """
    Container object containing entries for the trust framework and the evidence used to verify the claims
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
