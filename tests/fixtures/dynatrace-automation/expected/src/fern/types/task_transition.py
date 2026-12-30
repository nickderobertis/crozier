

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TaskTransition(UniversalBaseModel):
    """
    The TaskTransitionSerializer inlines the related workflow object and list of variables.
    Runtime is added as a property and calculated using the started_at and ended_at timestamps.
    """

    id: typing.Optional[str] = None
    task_name_from: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="taskNameFrom"), pydantic.Field(alias="taskNameFrom")
    ] = None
    task_name_to: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="taskNameTo"), pydantic.Field(alias="taskNameTo")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
