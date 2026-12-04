

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .links_definition import LinksDefinition
from .parameters_definition import ParametersDefinition


class Task(UniversalBaseModel):
    """
    Task.
    """

    links: typing_extensions.Annotated[
        typing.Optional[LinksDefinition], FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ] = None
    id: str = pydantic.Field()
    """
    The Task ID of this Task
    """

    name: str = pydantic.Field()
    """
    Name must be valid Template in the system
    """

    parameters: ParametersDefinition
    code: int = pydantic.Field()
    """
    The current status code of the Task
    """

    message: str = pydantic.Field()
    """
    Any messages (such as "success" or "in progress") for the Task
    """

    errors: typing.Optional[typing.List[typing.Any]] = pydantic.Field(default=None)
    """
    A list of errors reported back by AS3 for the given task
    """

    tenant: str = pydantic.Field()
    """
    Tenant associated with the Task
    """

    application: str = pydantic.Field()
    """
    Application associated with the Task
    """

    timestamp: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    timestamp of when the job was submitted (or updated for in progress jobs)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
