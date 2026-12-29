

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DebugOptions(UniversalBaseModel):
    """
    Shared request debug options for all cloudsearch RPC methods.
    """

    enable_debugging: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableDebugging"),
        pydantic.Field(
            alias="enableDebugging",
            description="If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.",
        ),
    ] = None
    """
    If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
