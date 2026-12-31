

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WasmPluginConfiguration(UniversalBaseModel):
    """
    The wasm plugin configuration
    """

    file: str = pydantic.Field()
    """
    The file path to the wasm file.
    """

    envs: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Environments that can be used in wasm.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
