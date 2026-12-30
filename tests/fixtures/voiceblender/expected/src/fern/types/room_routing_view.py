

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RoomRoutingView(UniversalBaseModel):
    matrix: typing.Dict[str, typing.List[str]] = pydantic.Field()
    """
    Listener-role → list of allowed source roles. Roles absent from the matrix default to full mesh.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
