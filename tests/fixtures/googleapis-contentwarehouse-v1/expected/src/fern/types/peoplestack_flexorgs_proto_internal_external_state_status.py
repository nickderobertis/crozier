

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .peoplestack_flexorgs_proto_internal_external_state_status_context_type import (
    PeoplestackFlexorgsProtoInternalExternalStateStatusContextType,
)
from .peoplestack_flexorgs_proto_internal_external_state_status_state import (
    PeoplestackFlexorgsProtoInternalExternalStateStatusState,
)


class PeoplestackFlexorgsProtoInternalExternalStateStatus(UniversalBaseModel):
    context_type: typing_extensions.Annotated[
        typing.Optional[PeoplestackFlexorgsProtoInternalExternalStateStatusContextType],
        FieldMetadata(alias="contextType"),
        pydantic.Field(alias="contextType"),
    ] = None
    state: typing.Optional[PeoplestackFlexorgsProtoInternalExternalStateStatusState] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
