

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_task_details import RepositoryWebrefTaskDetails


class RepositoryWebrefTaskData(UniversalBaseModel):
    is_readable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isReadable"),
        pydantic.Field(
            alias="isReadable",
            description="Signals about quality of data that was shown to raters. If document/query and concept description are readable.",
        ),
    ] = None
    """
    Signals about quality of data that was shown to raters. If document/query and concept description are readable.
    """

    item_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="itemId"), pydantic.Field(alias="itemId")
    ] = None
    project_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="projectId"), pydantic.Field(alias="projectId")
    ] = None
    task_details: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefTaskDetails],
        FieldMetadata(alias="taskDetails"),
        pydantic.Field(alias="taskDetails"),
    ] = None
    task_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="taskId"), pydantic.Field(alias="taskId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
