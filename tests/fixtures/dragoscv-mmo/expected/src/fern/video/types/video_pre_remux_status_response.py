

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.pre_remux_job import PreRemuxJob


class VideoPreRemuxStatusResponse(UniversalBaseModel):
    job: typing.Optional[PreRemuxJob] = None
    has_sidecar: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hasSidecar"), pydantic.Field(alias="hasSidecar")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
