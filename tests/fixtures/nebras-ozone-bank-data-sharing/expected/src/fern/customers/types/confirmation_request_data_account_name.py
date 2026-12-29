

import typing

from ...types.business_name import BusinessName
from ...types.person_name import PersonName

ConfirmationRequestDataAccountName = typing.Union[PersonName, BusinessName]
