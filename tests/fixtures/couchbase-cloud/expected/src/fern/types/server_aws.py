

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .aws_instances import AwsInstances


class ServerAws(UniversalBaseModel):
    instance_size: typing_extensions.Annotated[
        AwsInstances, FieldMetadata(alias="instanceSize"), pydantic.Field(alias="instanceSize")
    ]
    ebs_size_gib: typing_extensions.Annotated[
        int, FieldMetadata(alias="ebsSizeGib"), pydantic.Field(alias="ebsSizeGib")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
