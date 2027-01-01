

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .solace_topics import SolaceTopics


class AdditionalSubscriptionInfoSolaceDeployedEnvironmentsItemSolaceTopicsObject(UniversalBaseModel):
    default_syntax: typing_extensions.Annotated[
        typing.Optional[SolaceTopics], FieldMetadata(alias="defaultSyntax"), pydantic.Field(alias="defaultSyntax")
    ] = None
    mqtt_syntax: typing_extensions.Annotated[
        typing.Optional[SolaceTopics], FieldMetadata(alias="mqttSyntax"), pydantic.Field(alias="mqttSyntax")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
