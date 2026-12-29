

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Tool_Ladder(UniversalBaseModel):
    tool_type: typing_extensions.Annotated[
        typing.Literal["LADDER"], FieldMetadata(alias="toolType"), pydantic.Field(alias="toolType")
    ] = "LADDER"
    rungs: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Tool_Press(UniversalBaseModel):
    tool_type: typing_extensions.Annotated[
        typing.Literal["PRESS"], FieldMetadata(alias="toolType"), pydantic.Field(alias="toolType")
    ] = "PRESS"
    litres: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Tool = typing_extensions.Annotated[typing.Union[Tool_Ladder, Tool_Press], pydantic.Field(discriminator="tool_type")]
