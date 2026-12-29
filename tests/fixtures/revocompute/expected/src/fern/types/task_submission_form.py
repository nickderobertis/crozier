

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TaskSubmissionForm(UniversalBaseModel):
    files: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Input files; requirements depend on the selected task type.
    """

    input_roles: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Role ID corresponding positionally to each multipart files part.
    """

    input_paths: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Optional relative paths corresponding to files, used by multi-file task types.
    """

    task_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Enabled task-type name from GET /compute/api/types; omitted when it is supplied by the request path.
    """

    workspace: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional JSON-encoded version-2 workspace document.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
