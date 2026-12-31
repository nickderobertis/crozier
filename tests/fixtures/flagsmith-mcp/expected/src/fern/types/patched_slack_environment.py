

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PatchedSlackEnvironment(UniversalBaseModel):
    id: typing.Optional[int] = None
    channel_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Id of the slack channel to post messages to
    """

    enabled: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
