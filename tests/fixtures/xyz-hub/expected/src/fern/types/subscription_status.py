

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SubscriptionStatus(UniversalBaseModel):
    """
    The status of the subscription.
    """

    state: typing.Optional[str] = pydantic.Field(default=None)
    """
    The state of the subscription.
    """

    state_reason: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stateReason"),
        pydantic.Field(alias="stateReason", description="The reason for the current state."),
    ] = None
    """
    The reason for the current state.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
