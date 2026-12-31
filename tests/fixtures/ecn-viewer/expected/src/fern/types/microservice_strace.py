

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MicroserviceStrace(UniversalBaseModel):
    microservice_uuid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="microserviceUuid"), pydantic.Field(alias="microserviceUuid")
    ] = None
    strace_run: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="straceRun"), pydantic.Field(alias="straceRun")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
