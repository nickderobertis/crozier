

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminConfigClipDto(UniversalBaseModel):
    enabled: bool = pydantic.Field()
    """
    Whether the task is enabled
    """

    model_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="modelName"), pydantic.Field(alias="modelName", description="Name of the model to use")
    ]
    """
    Name of the model to use
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
