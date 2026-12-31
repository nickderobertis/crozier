

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .service_stats import ServiceStats


class NodeStats(UniversalBaseModel):
    status: str
    total_count: typing_extensions.Annotated[int, FieldMetadata(alias="totalCount"), pydantic.Field(alias="totalCount")]
    failed_over_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="failedOverCount"), pydantic.Field(alias="failedOverCount")
    ]
    unhealthy_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="unhealthyCount"), pydantic.Field(alias="unhealthyCount")
    ]
    service_stats: typing_extensions.Annotated[
        typing.List[ServiceStats], FieldMetadata(alias="serviceStats"), pydantic.Field(alias="serviceStats")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
