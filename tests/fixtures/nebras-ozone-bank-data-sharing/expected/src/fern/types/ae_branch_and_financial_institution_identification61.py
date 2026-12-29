

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_external_financial_institution_identification_code import AeExternalFinancialInstitutionIdentificationCode
from .ae_postal_address import AePostalAddress
from .identification1 import Identification1
from .name1 import Name1


class AeBranchAndFinancialInstitutionIdentification61(UniversalBaseModel):
    """
    Financial institution servicing an account for the creditor in case the transaction is a Debit transaction or Financial institution servicing an account for the Debtor in case the transaction is a Credit transaction.
    """

    scheme_name: typing_extensions.Annotated[
        AeExternalFinancialInstitutionIdentificationCode,
        FieldMetadata(alias="schemeName"),
        pydantic.Field(alias="schemeName"),
    ]
    identification: Identification1
    name: typing.Optional[Name1] = None
    postal_address: typing_extensions.Annotated[
        typing.Optional[AePostalAddress], FieldMetadata(alias="postalAddress"), pydantic.Field(alias="postalAddress")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
