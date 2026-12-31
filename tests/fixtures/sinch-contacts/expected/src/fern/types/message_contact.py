

import typing

from .contact_details import ContactDetails
from .contact_id import ContactId

MessageContact = typing.Union[ContactId, ContactDetails]
