

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_pfr_device_rd_metadata import AssistantPfrDeviceRdMetadata


class AssistantPfrSmartHomeIntentMetadata(UniversalBaseModel):
    """
    Used by the Smarthome Business Rules twiddler to determine whether to replace the top-scoring Smarthome intent with another.
    """

    device_rd_metadata: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantPfrDeviceRdMetadata]],
        FieldMetadata(alias="deviceRdMetadata"),
        pydantic.Field(
            alias="deviceRdMetadata",
            description="Each DeviceRdMetadata represents one device RD (device slot) in the intent. Note that each device RD could have multiple device groundings inside of it.",
        ),
    ] = None
    """
    Each DeviceRdMetadata represents one device RD (device slot) in the intent. Note that each device RD could have multiple device groundings inside of it.
    """

    intent_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="intentName"), pydantic.Field(alias="intentName")
    ] = None
    is_exact_match: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isExactMatch"),
        pydantic.Field(
            alias="isExactMatch",
            description="When num_constraints == num_constraints_satisfied, indicating all slot matchings are exact match.",
        ),
    ] = None
    """
    When num_constraints == num_constraints_satisfied, indicating all slot matchings are exact match.
    """

    is_grounded: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isGrounded"),
        pydantic.Field(
            alias="isGrounded",
            description="When num_grounded_args > 0, indicating there is at least one top-level argument is grounded.",
        ),
    ] = None
    """
    When num_grounded_args > 0, indicating there is at least one top-level argument is grounded.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
