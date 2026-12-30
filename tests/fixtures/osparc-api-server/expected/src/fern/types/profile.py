

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .first_name_str import FirstNameStr
from .groups import Groups
from .last_name_str import LastNameStr
from .lower_case_email_str import LowerCaseEmailStr
from .supported_locale import SupportedLocale
from .user_id_int import UserIdInt
from .user_role_enum import UserRoleEnum


class Profile(UniversalBaseModel):
    first_name: typing.Optional[FirstNameStr] = None
    last_name: typing.Optional[LastNameStr] = None
    language: typing.Optional[SupportedLocale] = pydantic.Field(default=None)
    """
    Persisted UI/communications language. None means no persisted choice.
    """

    id: UserIdInt
    login: LowerCaseEmailStr
    role: UserRoleEnum
    groups: typing.Optional[Groups] = None
    gravatar_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    md5 hash value of email to retrieve an avatar image from https://www.gravatar.com
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
