

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .put_api_v2timers_id_request_action_params import PutApiV2TimersIdRequestActionParams
from .put_api_v2timers_id_request_action_type import PutApiV2TimersIdRequestActionType


class PutApiV2TimersIdRequestAction(UniversalBaseModel):
    type: typing.Optional[PutApiV2TimersIdRequestActionType] = None
    params: typing.Optional[PutApiV2TimersIdRequestActionParams] = pydantic.Field(default=None)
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
