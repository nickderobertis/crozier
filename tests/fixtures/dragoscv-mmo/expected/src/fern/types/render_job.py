

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .render_job_format import RenderJobFormat
from .render_job_mode import RenderJobMode
from .render_stage import RenderStage


class RenderJob(UniversalBaseModel):
    id: str
    project_external_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="projectExternalId"), pydantic.Field(alias="projectExternalId")
    ]
    format: RenderJobFormat
    mode: RenderJobMode
    stage: RenderStage
    bytes: int
    error: typing.Optional[str] = None
    created_at: typing_extensions.Annotated[int, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    finished_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="finishedAt"), pydantic.Field(alias="finishedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
