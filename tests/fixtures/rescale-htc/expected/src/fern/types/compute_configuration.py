

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ComputeConfiguration(UniversalBaseModel):
    instance_type: typing_extensions.Annotated[
        str, FieldMetadata(alias="instanceType"), pydantic.Field(alias="instanceType")
    ]
    disk_size_gi_b: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="diskSizeGiB"), pydantic.Field(alias="diskSizeGiB")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
