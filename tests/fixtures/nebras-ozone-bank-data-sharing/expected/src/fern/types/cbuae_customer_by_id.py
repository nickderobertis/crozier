

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cbuae_customer_by_id_account_role import CbuaeCustomerByIdAccountRole
from .cbuae_customer_by_id_customer_category import CbuaeCustomerByIdCustomerCategory
from .cbuae_customer_by_id_customer_type import CbuaeCustomerByIdCustomerType
from .cbuae_verified_claim import CbuaeVerifiedClaim


class CbuaeCustomerById(UniversalBaseModel):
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

    customer_type: typing_extensions.Annotated[
        CbuaeCustomerByIdCustomerType,
        FieldMetadata(alias="customerType"),
        pydantic.Field(
            alias="customerType",
            description='Specifies the party type. Encoded with allowable values: "Delegate" - Used for business accounts when user has delegated authority to access the account , "Joint" - Customer is a joint owner of the account "Sole" - Customer is the sole owner of the account',
        ),
    ]
    """
    Specifies the party type. Encoded with allowable values: "Delegate" - Used for business accounts when user has delegated authority to access the account , "Joint" - Customer is a joint owner of the account "Sole" - Customer is the sole owner of the account
    """

    customer_category: typing_extensions.Annotated[
        CbuaeCustomerByIdCustomerCategory,
        FieldMetadata(alias="customerCategory"),
        pydantic.Field(alias="customerCategory", description="Category of Party"),
    ]
    """
    Category of Party
    """

    account_role: typing_extensions.Annotated[
        CbuaeCustomerByIdAccountRole,
        FieldMetadata(alias="accountRole"),
        pydantic.Field(
            alias="accountRole",
            description="Specifies the Party's role with respect to the related account. Allowed values \nare defined based on ISO 20022 definitions as follows:\n\n  - Administrator: The party that administers the account and is not the \n    account owner.\n  - Beneficiary: Ultimate party that is entitled to receive the benefits \n    of the ownership of the account.\n  - CustodianForMinor: Entity that holds the account on behalf of a legal \n    minor. Although the account is registered under the name of the minor, \n    the custodian retains control of the account.\n  - Granter: Granter role in the hedge funds industry.\n  - LegalGuardian: Party that has been appointed by a legal authority to act on \n    behalf of a person judged to be incapacitated.\n  - OtherParty: An other type of party. Used when a given account role cannot \n    be mapped to the role defined at the LFI.\n  - PowerOfAttorney: Power of attorney which is held by the party.\n  - Principal: Party acts as principal for the account for trading purposes.\n  - Protector: Person appointed under a trust instrument to direct or \n    restrain the trustees in relation to their administration of an account \n    held in trust. \n  - RegisteredShareholderName: Party for which shares are to be registered,\n    for share holding accounts only.\n  - SecondaryOwner: Entity that is not the primary owner when the ownership of \n    an account is split among several owners.\n  - SeniorManagingOfficial: Party that makes, or participates in the making of, \n    decisions that affect the whole, or a substantial part, of the business of \n    a customer of a reporting entity or that has the capacity to affect \n    significantly the financial standing of a customer of a reporting entity.\n  - Settlor: Entity that creates a trust or contributes assets to the trust.\n  - SuccessorOnDeath: Deceased's estate, or successor, to whom account \n    ownership will be transferred upon the death of one of the \n    owners.",
        ),
    ]
    """
    Specifies the Party's role with respect to the related account. Allowed values 
    are defined based on ISO 20022 definitions as follows:
    
      - Administrator: The party that administers the account and is not the 
        account owner.
      - Beneficiary: Ultimate party that is entitled to receive the benefits 
        of the ownership of the account.
      - CustodianForMinor: Entity that holds the account on behalf of a legal 
        minor. Although the account is registered under the name of the minor, 
        the custodian retains control of the account.
      - Granter: Granter role in the hedge funds industry.
      - LegalGuardian: Party that has been appointed by a legal authority to act on 
        behalf of a person judged to be incapacitated.
      - OtherParty: An other type of party. Used when a given account role cannot 
        be mapped to the role defined at the LFI.
      - PowerOfAttorney: Power of attorney which is held by the party.
      - Principal: Party acts as principal for the account for trading purposes.
      - Protector: Person appointed under a trust instrument to direct or 
        restrain the trustees in relation to their administration of an account 
        held in trust. 
      - RegisteredShareholderName: Party for which shares are to be registered,
        for share holding accounts only.
      - SecondaryOwner: Entity that is not the primary owner when the ownership of 
        an account is split among several owners.
      - SeniorManagingOfficial: Party that makes, or participates in the making of, 
        decisions that affect the whole, or a substantial part, of the business of 
        a customer of a reporting entity or that has the capacity to affect 
        significantly the financial standing of a customer of a reporting entity.
      - Settlor: Entity that creates a trust or contributes assets to the trust.
      - SuccessorOnDeath: Deceased's estate, or successor, to whom account 
        ownership will be transferred upon the death of one of the 
        owners.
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
