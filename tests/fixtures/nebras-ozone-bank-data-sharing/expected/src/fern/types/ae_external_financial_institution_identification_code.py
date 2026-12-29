

import typing

from .ae_external_financial_institution_identification_code_one import (
    AeExternalFinancialInstitutionIdentificationCodeOne,
)
from .ae_external_financial_institution_identification_code_zero import (
    AeExternalFinancialInstitutionIdentificationCodeZero,
)

AeExternalFinancialInstitutionIdentificationCode = typing.Union[
    AeExternalFinancialInstitutionIdentificationCodeZero, AeExternalFinancialInstitutionIdentificationCodeOne
]
