

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Action(UniversalBaseModel):
    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    [Required] Title of the action.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    [Optional] Url of the action.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
