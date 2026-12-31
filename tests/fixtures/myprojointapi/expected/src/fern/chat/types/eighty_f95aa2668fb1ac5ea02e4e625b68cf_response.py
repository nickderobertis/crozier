

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.chat import Chat


class EightyF95Aa2668Fb1Ac5Ea02E4E625B68CfResponse(UniversalBaseModel):
    success: typing.Optional[bool] = None
    new_chat: typing.Optional[Chat] = pydantic.Field(default=None)
    """
    Details of the new chat if created
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
