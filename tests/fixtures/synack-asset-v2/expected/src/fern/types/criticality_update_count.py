

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CriticalityUpdateCount(UniversalBaseModel):
    updated_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="updatedCount"),
        pydantic.Field(alias="updatedCount", description="Number of assets updated."),
    ] = None
    """
    Number of assets updated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
