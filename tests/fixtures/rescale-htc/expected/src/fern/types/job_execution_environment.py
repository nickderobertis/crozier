

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class JobExecutionEnvironment(UniversalBaseModel):
    instance_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="instanceId"), pydantic.Field(alias="instanceId")
    ] = None
    instance_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="instanceType"), pydantic.Field(alias="instanceType")
    ] = None
    architecture: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
