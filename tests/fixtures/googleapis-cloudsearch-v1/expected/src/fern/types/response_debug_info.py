

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ResponseDebugInfo(UniversalBaseModel):
    """
    Debugging information about the response.
    """

    formatted_debug_info: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="formattedDebugInfo"),
        pydantic.Field(alias="formattedDebugInfo", description="General debug info formatted for display."),
    ] = None
    """
    General debug info formatted for display.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
