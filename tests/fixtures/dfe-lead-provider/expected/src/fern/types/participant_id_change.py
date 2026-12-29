

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ParticipantIdChange(UniversalBaseModel):
    """
    The details of a participant ID change
    """

    from_participant_id: str = pydantic.Field()
    """
    The unique identifier of the changed from participant training record
    """

    to_participant_id: str = pydantic.Field()
    """
    The unique identifier of the changed to participant training record
    """

    changed_at: str = pydantic.Field()
    """
    The date and time the participant ID change was made
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
