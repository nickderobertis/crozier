

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .app_access_actions_item import AppAccessActionsItem
from .app_access_limits import AppAccessLimits
from .app_access_organization import AppAccessOrganization
from .app_access_password import AppAccessPassword
from .app_access_person import AppAccessPerson


class AppAccess(UniversalBaseModel):
    actions: typing.List[AppAccessActionsItem]
    app_id: str
    limits: AppAccessLimits
    organization: typing.Optional[AppAccessOrganization] = pydantic.Field(default=None)
    """
    The organization that owns the app, whose every member opens it; null on a person's own app.
    """

    password: typing.Optional[AppAccessPassword] = pydantic.Field(default=None)
    """
    When the app's password was set; null when it has none. A password opens the app only while `actions` names `set_password`. The password itself is in no answer.
    """

    people: typing.List[AppAccessPerson]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
