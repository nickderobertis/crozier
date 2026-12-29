

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .participants_filter_training_status import ParticipantsFilterTrainingStatus


class ParticipantsFilter(UniversalBaseModel):
    """
    Filter participants to return more specific results
    """

    cohort: typing.Optional[str] = pydantic.Field(default=None)
    """
    Return participants from the specified cohort or cohorts. This is a comma delimited string of years.
    """

    updated_since: typing.Optional[str] = pydantic.Field(default=None)
    """
    Return only records that have been updated since this date and time (ISO 8601 date format)
    """

    training_status: typing.Optional[ParticipantsFilterTrainingStatus] = pydantic.Field(default=None)
    """
    Return participants with the specified training status
    """

    from_participant_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Return participants that have this from participant ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
