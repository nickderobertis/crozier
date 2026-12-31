

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ai_action_cost import AiActionCost


class AiActionsResponse(UniversalBaseModel):
    success: bool
    message: str
    data: typing.Dict[str, AiActionCost] = pydantic.Field()
    """
    Map of AI action key to its credit cost per mode, containing an entry for every action in
    `AiActionKey`. The values below are illustrative only — real costs come from server-side
    configuration, so read them from this endpoint rather than hardcoding them.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
