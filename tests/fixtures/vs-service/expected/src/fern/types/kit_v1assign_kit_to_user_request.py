

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class KitV1AssignKitToUserRequest(UniversalBaseModel):
    """
    Request for assigning a kit to a user
    """

    user_id: typing.Optional[str] = None
    user_game_name: typing.Optional[str] = None
    kit_name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
