

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .ip_condition_ip_condition_type import IpConditionIpConditionType
from .throttle_condition import ThrottleCondition


class IpCondition(ThrottleCondition):
    ending_ip: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="endingIP"), pydantic.Field(alias="endingIP")
    ] = None
    ip_condition_type: typing_extensions.Annotated[
        typing.Optional[IpConditionIpConditionType],
        FieldMetadata(alias="ipConditionType"),
        pydantic.Field(alias="ipConditionType"),
    ] = None
    specific_ip: typing_extensions.Annotated[str, FieldMetadata(alias="specificIP"), pydantic.Field(alias="specificIP")]
    starting_ip: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="startingIP"), pydantic.Field(alias="startingIP")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
