

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .account_holder_name import AccountHolderName
from .account_holder_short_name import AccountHolderShortName
from .ae_branch_and_financial_institution_identification61 import AeBranchAndFinancialInstitutionIdentification61
from .ae_cash_account50 import AeCashAccount50
from .cbuae_beneficiary_beneficiary_type import CbuaeBeneficiaryBeneficiaryType


class CbuaeBeneficiary(UniversalBaseModel):
    """
    The properties of a given beneficiary.
    """

    account_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="accountId"),
        pydantic.Field(
            alias="accountId",
            description="The account identifer for the account that the beneficiary is associated with.",
        ),
    ]
    """
    The account identifer for the account that the beneficiary is associated with.
    """

    beneficiary_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="beneficiaryId"),
        pydantic.Field(alias="beneficiaryId", description="Unique identifier for the beneficiary resource"),
    ]
    """
    Unique identifier for the beneficiary resource
    """

    beneficiary_type: typing_extensions.Annotated[
        CbuaeBeneficiaryBeneficiaryType,
        FieldMetadata(alias="beneficiaryType"),
        pydantic.Field(
            alias="beneficiaryType",
            description="Specifies the Beneficiary Type. Encoded with allowable values of: 'Activated' - Beneficiary has been added to the beneficiary list using SCA. 'NotActivated' - Beneficiary has been added to the beneficiary list without SCA",
        ),
    ]
    """
    Specifies the Beneficiary Type. Encoded with allowable values of: 'Activated' - Beneficiary has been added to the beneficiary list using SCA. 'NotActivated' - Beneficiary has been added to the beneficiary list without SCA
    """

    added_via_of: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="addedViaOF"),
        pydantic.Field(
            alias="addedViaOF",
            description="Indicates whether the Beneficiary record was created as part of an Open Finance (OF) payment. If false, the Beneficiary was created through an existing LFI channel.",
        ),
    ]
    """
    Indicates whether the Beneficiary record was created as part of an Open Finance (OF) payment. If false, the Beneficiary was created through an existing LFI channel.
    """

    account_holder_name: typing_extensions.Annotated[
        typing.Optional[AccountHolderName],
        FieldMetadata(alias="accountHolderName"),
        pydantic.Field(alias="accountHolderName"),
    ] = None
    account_holder_short_name: typing_extensions.Annotated[
        typing.Optional[AccountHolderShortName],
        FieldMetadata(alias="accountHolderShortName"),
        pydantic.Field(alias="accountHolderShortName"),
    ] = None
    reference: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique and immutable identifier used to identify the beneficiary resource. This identifier has no meaning to the account owner.
    """

    supplementary_data: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="supplementaryData"),
        pydantic.Field(
            alias="supplementaryData",
            description="Any additional data stored with the beneficiary that is displayed to the User.",
        ),
    ] = None
    """
    Any additional data stored with the beneficiary that is displayed to the User.
    """

    servicer: typing.Optional[AeBranchAndFinancialInstitutionIdentification61] = None
    creditor_account: typing_extensions.Annotated[
        typing.Optional[typing.List[AeCashAccount50]],
        FieldMetadata(alias="creditorAccount"),
        pydantic.Field(alias="creditorAccount", description="List of Creditor Accounts for the beneficiary."),
    ] = None
    """
    List of Creditor Accounts for the beneficiary.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
