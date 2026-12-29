

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TagsUpdate(UniversalBaseModel):
    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether tags are enabled
    """

    sidebar_web: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="sidebarWeb"),
        pydantic.Field(alias="sidebarWeb", description="Whether tags appear in web sidebar"),
    ] = None
    """
    Whether tags appear in web sidebar
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
