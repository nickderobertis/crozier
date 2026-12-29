

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VeyruInternAnchor(UniversalBaseModel):
    """
    Anchor for a timeline event in the Veyru intern-mode lifecycle.

    Used for both the intern-join moment and the intern-takeover moment.
    ``target_message_id`` is the first ``MessageSent`` on the link channel
    after the anchor fired, so the frontend can scroll to that point.
    """

    round_number: int
    target_message_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
