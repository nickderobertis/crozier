

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_verticals_homeautomation_proto_concierge_features import (
    AssistantVerticalsHomeautomationProtoConciergeFeatures,
)


class AssistantVerticalsHomeautomationProtoSupportedStructureFeatures(UniversalBaseModel):
    """
    The features a structure supports.
    """

    concierge_features: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoConciergeFeatures],
        FieldMetadata(alias="conciergeFeatures"),
        pydantic.Field(alias="conciergeFeatures"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
