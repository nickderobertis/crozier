

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ParticipantTransfersTransferJoining(UniversalBaseModel):
    school_urn: str = pydantic.Field()
    """
    The URN of the school the participant is joining
    """

    provider: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the provider the participant is joining
    """

    date: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    The date the participant will be joining the school
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
