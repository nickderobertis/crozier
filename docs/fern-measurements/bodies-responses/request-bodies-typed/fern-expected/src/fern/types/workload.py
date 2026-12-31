

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Workload_Wasm(UniversalBaseModel):
    kind: typing.Literal["wasm"] = "wasm"
    module: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Workload_Service(UniversalBaseModel):
    kind: typing.Literal["service"] = "service"
    service: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Workload = typing_extensions.Annotated[
    typing.Union[Workload_Wasm, Workload_Service], pydantic.Field(discriminator="kind")
]
