

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class OnboardingProgress(UniversalBaseModel):
    id: typing.Optional[str] = None
    user_id: typing.Optional[str] = None
    completed_steps: typing.Optional[typing.List[str]] = None
    current_step: typing.Optional[str] = None
    workspace_name: typing.Optional[str] = None
    workspace_description: typing.Optional[str] = None
    workspace_avatar_url: typing.Optional[str] = None
    profile_completed: typing.Optional[bool] = None
    tour_completed: typing.Optional[bool] = None
    completed_at: typing.Optional[dt.datetime] = None
    use_case: typing.Optional[str] = None
    flow_type: typing.Optional[str] = None
    invited_emails: typing.Optional[typing.List[str]] = None
    theme_preference: typing.Optional[str] = None
    language_preference: typing.Optional[str] = None
    notifications_enabled: typing.Optional[bool] = None
    team_workspace_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
