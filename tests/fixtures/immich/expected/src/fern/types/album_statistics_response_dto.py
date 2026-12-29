

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AlbumStatisticsResponseDto(UniversalBaseModel):
    not_shared: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="notShared"),
        pydantic.Field(alias="notShared", description="Number of non-shared albums"),
    ]
    """
    Number of non-shared albums
    """

    owned: int = pydantic.Field()
    """
    Number of owned albums
    """

    shared: int = pydantic.Field()
    """
    Number of shared albums
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
