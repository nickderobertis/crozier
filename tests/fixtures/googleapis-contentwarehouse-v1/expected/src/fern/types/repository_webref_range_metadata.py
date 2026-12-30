

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefRangeMetadata(UniversalBaseModel):
    """
    Metadata keeper for an annotated range of a segment. Next available tag: 3.
    """

    begin_offset: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="beginOffset"),
        pydantic.Field(alias="beginOffset", description="Start index of range (within the segment) being annotated."),
    ] = None
    """
    Start index of range (within the segment) being annotated.
    """

    token_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="tokenCount"),
        pydantic.Field(alias="tokenCount", description="Number of tokens in the range being annotated."),
    ] = None
    """
    Number of tokens in the range being annotated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
