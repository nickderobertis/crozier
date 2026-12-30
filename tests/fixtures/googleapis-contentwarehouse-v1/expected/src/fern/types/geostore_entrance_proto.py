

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_entrance_proto_allowance import GeostoreEntranceProtoAllowance


class GeostoreEntranceProto(UniversalBaseModel):
    """
    This protocol buffer holds entrance-specific attributes for features of type TYPE_ENTRANCE.
    """

    allowance: typing.Optional[GeostoreEntranceProtoAllowance] = None
    can_enter: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canEnter"),
        pydantic.Field(alias="canEnter", description="DEPRECATED. Please use enter_or_exit instead."),
    ] = None
    """
    DEPRECATED. Please use enter_or_exit instead.
    """

    can_exit: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canExit"),
        pydantic.Field(
            alias="canExit",
            description="Whether the target can be entered through this entrance. Whether the target can be exited through this entrance.",
        ),
    ] = None
    """
    Whether the target can be entered through this entrance. Whether the target can be exited through this entrance.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
