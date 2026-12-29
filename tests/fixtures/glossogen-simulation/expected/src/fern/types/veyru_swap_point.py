

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VeyruSwapPoint(UniversalBaseModel):
    """
    Anchor for the moment agents were swapped between teams.

    ``target_message_id`` is the first ``MessageSent`` on a link channel
    after the swap fired, used by the frontend to scroll the timeline
    to that exact point. ``swapped_observer_display_names`` are the
    two observers who exchanged teams, in stable order.
    """

    round_number: int
    target_message_id: str
    swapped_observer_display_names: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
