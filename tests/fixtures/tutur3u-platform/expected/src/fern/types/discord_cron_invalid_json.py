

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .discord_cron_invalid_json_error import DiscordCronInvalidJsonError


class DiscordCronInvalidJson(UniversalBaseModel):
    ok: bool
    error: DiscordCronInvalidJsonError

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
