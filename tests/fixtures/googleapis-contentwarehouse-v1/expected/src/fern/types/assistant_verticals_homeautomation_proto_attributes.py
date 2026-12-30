

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_verticals_homeautomation_proto_attribute import AssistantVerticalsHomeautomationProtoAttribute


class AssistantVerticalsHomeautomationProtoAttributes(UniversalBaseModel):
    """
    LINT.IfChange(proto_attributes)
    """

    attribute_protos: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantVerticalsHomeautomationProtoAttribute]],
        FieldMetadata(alias="attributeProtos"),
        pydantic.Field(alias="attributeProtos"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
