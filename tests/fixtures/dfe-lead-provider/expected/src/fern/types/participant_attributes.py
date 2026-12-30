

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .participant_ecf_enrolment import ParticipantEcfEnrolment
from .participant_id_change import ParticipantIdChange


class ParticipantAttributes(UniversalBaseModel):
    full_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The full name of the participant
    """

    teacher_reference_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Teacher Reference Number (TRN) for this participant
    """

    ecf_enrolments: typing.Optional[typing.List[ParticipantEcfEnrolment]] = None
    participant_id_changes: typing.Optional[typing.List[ParticipantIdChange]] = None
    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time the participant was last updated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
