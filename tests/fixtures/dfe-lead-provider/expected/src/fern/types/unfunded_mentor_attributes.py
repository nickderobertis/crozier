

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UnfundedMentorAttributes(UniversalBaseModel):
    full_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The full name of this unfunded mentor
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    The email address registered for this unfunded mentor
    """

    teacher_reference_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Teacher Reference Number (TRN) for this unfunded mentor
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the unfunded mentor was created
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the unfunded mentor was last updated
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
