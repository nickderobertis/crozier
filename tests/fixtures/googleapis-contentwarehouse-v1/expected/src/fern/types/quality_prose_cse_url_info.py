

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityProseCseUrlInfo(UniversalBaseModel):
    cse_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cseId"),
        pydantic.Field(
            alias="cseId",
            description="There were defined back in 2007, but were never used. optional string label = 2; optional uint64 user = 3; optional float score = 4;",
        ),
    ] = None
    """
    There were defined back in 2007, but were never used. optional string label = 2; optional uint64 user = 3; optional float score = 4;
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
