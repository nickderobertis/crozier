

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LiveKitPermissions(UniversalBaseModel):
    can_publish: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Allow publishing tracks. Default true.
    """

    can_subscribe: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Allow subscribing to remote tracks. Default true.
    """

    can_publish_data: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Allow publishing data channel messages. Default false (audio bridge does not use data).
    """

    room_admin: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Grant admin actions on the room (e.g., server-side MuteTrack of remote participants). Default false.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
