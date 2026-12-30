

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantGroundingRankerDeviceContactAffinityFeatures(UniversalBaseModel):
    """
    Device contact affinity from android call logs.
    """

    aggregate_affinity: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="aggregateAffinity"), pydantic.Field(alias="aggregateAffinity")
    ] = None
    call_affinity: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="callAffinity"), pydantic.Field(alias="callAffinity")
    ] = None
    message_affinity: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="messageAffinity"), pydantic.Field(alias="messageAffinity")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
