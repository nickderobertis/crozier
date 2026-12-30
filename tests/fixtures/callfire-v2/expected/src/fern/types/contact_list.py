

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .contact_list_status import ContactListStatus


class ContactList(UniversalBaseModel):
    """
    Represents a contact list in CallFire system
    """

    created: typing.Optional[int] = pydantic.Field(default=None)
    """
    A time when a given resource was created, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    An Id of a contact list
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A name of a contact list
    """

    size: typing.Optional[int] = pydantic.Field(default=None)
    """
    A number of contacts in a contact list
    """

    status: typing.Optional[ContactListStatus] = pydantic.Field(default=None)
    """
    A current status of a contact list, available values: ACTIVE - contact list is ready, VALIDATING - contact list validation is in progress, IMPORTING - importing is in progress, IMPORT_FAILED - in case of errors occurred during the importing, ERRORS - contact list has validation errors, DELETED - contact list was deleted, PARSE_FAILED - contacts cannot be parsed, COLUMN_TOO_LARGE - if size of phone number or any other column exceeds 255 characters
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
