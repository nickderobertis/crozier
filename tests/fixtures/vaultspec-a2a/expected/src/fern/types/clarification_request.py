

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .clarification_question import ClarificationQuestion
from .clarification_request_type import ClarificationRequestType


class ClarificationRequest(UniversalBaseModel):
    """
    The bounded question set a parked run is waiting on.

    This is the interrupt payload verbatim: what the node raises, what the
    checkpoint holds while the run is parked, and what the recovery snapshot
    discloses. ``type`` is carried rather than implied because the checkpoint
    holds interrupts of several kinds side by side and the discriminator is how a
    reader tells a clarification from an approval.
    """

    type: typing.Optional[ClarificationRequestType] = None
    request_id: str
    questions: typing.List[ClarificationQuestion]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
