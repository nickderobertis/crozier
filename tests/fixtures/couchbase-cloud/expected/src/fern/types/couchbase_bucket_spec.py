

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .conflict_resolution import ConflictResolution


class CouchbaseBucketSpec(UniversalBaseModel):
    name: str
    memory_quota: typing_extensions.Annotated[
        int, FieldMetadata(alias="memoryQuota"), pydantic.Field(alias="memoryQuota")
    ]
    replicas: typing.Optional[int] = None
    conflict_resolution: typing_extensions.Annotated[
        typing.Optional[ConflictResolution],
        FieldMetadata(alias="conflictResolution"),
        pydantic.Field(alias="conflictResolution"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
