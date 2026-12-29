

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminConfigDuplicateDetectionDto(UniversalBaseModel):
    enabled: bool = pydantic.Field()
    """
    Whether the task is enabled
    """

    max_distance: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="maxDistance"),
        pydantic.Field(alias="maxDistance", description="Maximum distance threshold for duplicate detection"),
    ]
    """
    Maximum distance threshold for duplicate detection
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
