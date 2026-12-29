

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TrawlerContentRangeInfo(UniversalBaseModel):
    """
    Parsed version of a Content-Range field, which in http might look like: Content-Range: bytes 500-999/3156
    """

    end_pos: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="EndPos"), pydantic.Field(alias="EndPos")
    ] = None
    start_pos: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="StartPos"),
        pydantic.Field(
            alias="StartPos",
            description="In ContentRange, the first byte is 0 (rather than 1), and the positions are inclusive. Thus, length is EndPos+1-StartPos",
        ),
    ] = None
    """
    In ContentRange, the first byte is 0 (rather than 1), and the positions are inclusive. Thus, length is EndPos+1-StartPos
    """

    total_length: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="TotalLength"), pydantic.Field(alias="TotalLength")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
