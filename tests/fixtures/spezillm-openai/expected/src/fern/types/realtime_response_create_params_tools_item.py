

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_response_create_params_tools_item_type import RealtimeResponseCreateParamsToolsItemType


class RealtimeResponseCreateParamsToolsItem(UniversalBaseModel):
    type: typing.Optional[RealtimeResponseCreateParamsToolsItemType] = pydantic.Field(default=None)
    """
    The type of the tool, i.e. `function`.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the function.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The description of the function, including guidance on when and how 
    to call it, and guidance about what to tell the user when calling 
    (if anything).
    """

    parameters: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Parameters of the function in JSON Schema.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
