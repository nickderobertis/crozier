

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .input_value_request_type import InputValueRequestType


class InputValueRequest(UniversalBaseModel):
    components: typing.Optional[typing.List[str]] = None
    input_value: typing.Optional[str] = None
    session: typing.Optional[str] = None
    type: typing.Optional[InputValueRequestType] = pydantic.Field(default=None)
    """
    Defines on which components the input value should be applied. 'any' applies to all input components.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
