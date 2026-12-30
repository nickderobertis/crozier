

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2timers_id_response_action_params import GetApiV2TimersIdResponseActionParams
from .get_api_v2timers_id_response_action_type import GetApiV2TimersIdResponseActionType


class GetApiV2TimersIdResponseAction(UniversalBaseModel):
    type: typing.Optional[GetApiV2TimersIdResponseActionType] = None
    params: typing.Optional[GetApiV2TimersIdResponseActionParams] = pydantic.Field(default=None)
    """
    These vary depending on the Timer Type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
