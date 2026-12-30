

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .shingle_source import ShingleSource


class ShingleInfoPerDocData(UniversalBaseModel):
    """
    This message represents shingle-related information obtained from a document.
    """

    num_shingles: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numShingles"),
        pydantic.Field(alias="numShingles", description="Total number of shingles in the document."),
    ] = None
    """
    Total number of shingles in the document.
    """

    source: typing.Optional[typing.List[ShingleSource]] = pydantic.Field(default=None)
    """
    A list of all sources.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
