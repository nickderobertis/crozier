

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MemoriesResponse(UniversalBaseModel):
    duration: int = pydantic.Field()
    """
    Memory duration in seconds
    """

    enabled: bool = pydantic.Field()
    """
    Whether memories are enabled
    """

    sidebar_web: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="sidebarWeb"),
        pydantic.Field(alias="sidebarWeb", description="Whether memories appear in web sidebar"),
    ]
    """
    Whether memories appear in web sidebar
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
