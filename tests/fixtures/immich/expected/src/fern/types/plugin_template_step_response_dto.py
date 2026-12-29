

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PluginTemplateStepResponseDto(UniversalBaseModel):
    config: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Step configuration
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the step is enabled
    """

    method: str = pydantic.Field()
    """
    Step plugin method
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
