

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .peoplestack_flexorgs_proto_internal_external_application import (
    PeoplestackFlexorgsProtoInternalExternalApplication,
)
from .peoplestack_flexorgs_proto_internal_external_state_status import (
    PeoplestackFlexorgsProtoInternalExternalStateStatus,
)


class PeoplestackFlexorgsProtoInternalExternal(UniversalBaseModel):
    application: typing.Optional[PeoplestackFlexorgsProtoInternalExternalApplication] = pydantic.Field(default=None)
    """
    All evaluations are done within the context of a given application, e.g., "Gmail" and should not be reused in other apps.
    """

    state_status: typing_extensions.Annotated[
        typing.Optional[typing.List[PeoplestackFlexorgsProtoInternalExternalStateStatus]],
        FieldMetadata(alias="stateStatus"),
        pydantic.Field(
            alias="stateStatus",
            description='* There can be multiple states based on the context: 1. AUTOCOMPLETE + Gmail - context 1 2. AUTOCOMPLETE + Chat/Dynamite - context 2 3. "SOME OTHER ACTION" + Gmail - context 3 A client should identify whether a patrticular context is present in the list and only if one is found - use the state that goes alogn with the context, otherwise the client should default to whatever is the safe assumption about "internality/externality" the application should be making (likely, consider everything not explicitly "internal" as "external").',
        ),
    ] = None
    """
    * There can be multiple states based on the context: 1. AUTOCOMPLETE + Gmail - context 1 2. AUTOCOMPLETE + Chat/Dynamite - context 2 3. "SOME OTHER ACTION" + Gmail - context 3 A client should identify whether a patrticular context is present in the list and only if one is found - use the state that goes alogn with the context, otherwise the client should default to whatever is the safe assumption about "internality/externality" the application should be making (likely, consider everything not explicitly "internal" as "external").
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
