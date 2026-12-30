

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .app_access_person_person import AppAccessPersonPerson
from .app_access_person_role import AppAccessPersonRole
from .app_access_person_state import AppAccessPersonState


class AppAccessPerson(UniversalBaseModel):
    claimed_at: typing.Optional[dt.datetime] = None
    email: str = pydantic.Field()
    """
    The address invited.
    """

    id: str
    invited_at: dt.datetime
    person: typing.Optional[AppAccessPersonPerson] = pydantic.Field(default=None)
    """
    The account that accepted the invite, when the identity service names it.
    """

    role: AppAccessPersonRole
    state: AppAccessPersonState = pydantic.Field()
    """
    `pending` until a person signs in at the app with the address, `active` after.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
