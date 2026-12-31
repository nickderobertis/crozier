

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class AiGenerateRequestInput(UniversalBaseModel):
    """
    Required, though every field inside it is optional and defaults to an empty string. At
    least one of `text`, `context`, or `jobDescription` must be non-empty or the request fails
    with `400`. Per-action character limits apply — see `GET /ai/actions`.
    """

    text: typing.Optional[str] = None
    context: typing.Optional[str] = None
    job_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="jobDescription"),
        pydantic.Field(
            alias="jobDescription",
            description="Silently truncated to the action's own job-description limit rather than rejected.",
        ),
    ] = None
    """
    Silently truncated to the action's own job-description limit rather than rejected.
    """

    instructions: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
