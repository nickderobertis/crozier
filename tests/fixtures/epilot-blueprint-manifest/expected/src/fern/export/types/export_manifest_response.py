

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.job_id import JobId


class ExportManifestResponse(UniversalBaseModel):
    job_id: typing_extensions.Annotated[
        typing.Optional[JobId], FieldMetadata(alias="jobId"), pydantic.Field(alias="jobId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
