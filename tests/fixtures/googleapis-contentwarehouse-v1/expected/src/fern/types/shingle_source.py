

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ShingleSource(UniversalBaseModel):
    """
    This message represents a source of shingles. Used by ShingleInfoPerDocData.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Hash-value of the URL.
    """

    num_shingles: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numShingles"),
        pydantic.Field(alias="numShingles", description="Number of shingles originating from this source."),
    ] = None
    """
    Number of shingles originating from this source.
    """

    timestamp: typing.Optional[int] = pydantic.Field(default=None)
    """
    First-seen timestamp of the source.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
