

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminConfigUserDto(UniversalBaseModel):
    delete_delay: typing_extensions.Annotated[
        int, FieldMetadata(alias="deleteDelay"), pydantic.Field(alias="deleteDelay", description="Delete delay")
    ]
    """
    Delete delay
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
