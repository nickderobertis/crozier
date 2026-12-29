

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_external_financial_institution_identification_code import AeExternalFinancialInstitutionIdentificationCode
from .identification1 import Identification1


class AeBranchAndFinancialInstitutionIdentification50(UniversalBaseModel):
    """
    Party that manages the account on behalf of the account owner, that is manages the registration and booking of entries on the account, calculates balances on the account and provides information about the account.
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
