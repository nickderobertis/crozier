

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Connector(UniversalBaseModel):
    """
    A connector configuration which is attached to the space and can act as Listener or Processor.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The connector ID, which should correspond to one of the existing connectors in Data Hub.
    """

    event_types: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="eventTypes"),
        pydantic.Field(
            alias="eventTypes",
            description="An array of strings where each of the elements, describes the type of event and in which phase Data Hub should notify the connector.",
        ),
    ] = None
    """
    An array of strings where each of the elements, describes the type of event and in which phase Data Hub should notify the connector.
    """

    params: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    An arbitrary object containing additional properties which are passed to the connector together within the event sent by Data Hub. It can be used to configure the connector per-space basis.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
