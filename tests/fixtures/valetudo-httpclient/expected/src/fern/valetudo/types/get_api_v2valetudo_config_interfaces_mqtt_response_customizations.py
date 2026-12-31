

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetApiV2ValetudoConfigInterfacesMqttResponseCustomizations(UniversalBaseModel):
    topic_prefix: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="topicPrefix"),
        pydantic.Field(
            alias="topicPrefix",
            description='You can override the default "valetudo" mqtt topic prefix if you e.g. prefer to group all your mqtt stuff by rooms/floors/protocols',
        ),
    ] = None
    """
    You can override the default "valetudo" mqtt topic prefix if you e.g. prefer to group all your mqtt stuff by rooms/floors/protocols
    """

    provide_map_data: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="provideMapData"),
        pydantic.Field(
            alias="provideMapData",
            description="If for some reason you're not interested in receiving map data via MQTT, you can disable that here.",
        ),
    ] = None
    """
    If for some reason you're not interested in receiving map data via MQTT, you can disable that here.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
