

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AppsPeopleOzExternalMergedpeopleapiEmailSignupEmailMetadata(UniversalBaseModel):
    """
    Additional metadata for a signup email. This will only be set if the email's classification is SIGNUP_EMAIL.
    """

    primary: typing.Optional[bool] = pydantic.Field(default=None)
    """
    This is considered to be the primary signup email. At most 1 signup email will have this set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
