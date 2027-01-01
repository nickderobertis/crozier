

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BucketStats(UniversalBaseModel):
    status: str
    total_count: typing_extensions.Annotated[int, FieldMetadata(alias="totalCount"), pydantic.Field(alias="totalCount")]
    unhealthy_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="unhealthyCount"), pydantic.Field(alias="unhealthyCount")
    ]
    health_stats: typing_extensions.Annotated[
        typing.Dict[str, str], FieldMetadata(alias="healthStats"), pydantic.Field(alias="healthStats")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
