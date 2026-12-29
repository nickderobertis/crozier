

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_external_financial_institution_identification_code import AeExternalFinancialInstitutionIdentificationCode
from .identification1 import Identification1


class AeBranchAndFinancialInstitutionIdentification51(UniversalBaseModel):
    """
    Creditor Agent refers to the Financial Institution that manages the account on behalf of the scheduled payment beneficiary party, managing registration, booking of entries on the account, calculating balances on the account and providing information about the account. This is the servicing Financial Institution of the Beneficiary account.
    """

    scheme_name: typing_extensions.Annotated[
        AeExternalFinancialInstitutionIdentificationCode,
        FieldMetadata(alias="schemeName"),
        pydantic.Field(alias="schemeName"),
    ]
    identification: Identification1

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
