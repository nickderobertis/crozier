

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SpComponentResetError_ResetSpOfLocalSled(UniversalBaseModel):
    """
    The error type returned by the `sp_component_reset()` MGS endpoint.
    """

    state: typing.Literal["reset_sp_of_local_sled"] = "reset_sp_of_local_sled"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpComponentResetError_Other(UniversalBaseModel):
    """
    The error type returned by the `sp_component_reset()` MGS endpoint.
    """

    state: typing.Literal["other"] = "other"
    error_code: typing.Optional[str] = None
    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


SpComponentResetError = typing_extensions.Annotated[
    typing.Union[SpComponentResetError_ResetSpOfLocalSled, SpComponentResetError_Other],
    pydantic.Field(discriminator="state"),
]
