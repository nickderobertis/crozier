

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Action(UniversalBaseModel):
    """
    A custom action that can be triggered on the bundle
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human-readable name for this action
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A description of the purpose of this action
    """

    modifies: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the action can change any managed resource
    """

    stateless: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the action is purely informational
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
