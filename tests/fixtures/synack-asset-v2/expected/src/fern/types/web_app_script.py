

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .web_app_script_role import WebAppScriptRole


class WebAppScript(UniversalBaseModel):
    uid: str = pydantic.Field()
    """
    UID of the session handling script
    """

    role: WebAppScriptRole = pydantic.Field()
    """
    Type of the script
    """

    data: str = pydantic.Field()
    """
    Body of the script
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
