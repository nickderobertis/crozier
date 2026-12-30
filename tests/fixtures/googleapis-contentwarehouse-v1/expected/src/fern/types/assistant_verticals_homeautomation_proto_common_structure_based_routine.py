

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_verticals_homeautomation_proto_common_structure_based_routine_security_level import (
    AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutineSecurityLevel,
)
from .assistant_verticals_homeautomation_proto_common_structure_based_routine_trigger import (
    AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutineTrigger,
)
from .assistant_verticals_homeautomation_proto_common_structure_based_routine_type import (
    AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutineType,
)


class AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutine(UniversalBaseModel):
    """
    Routines team stores the core Structure Based Routine data as the payload. We will add specific metadata on a per-need basis. LINT.IfChange(proto_structure_based_routine) Next id: 12 These two forms of payload are equivalent data in different formats and both will be stored in Home Graph. 1. The internal format will fan out to the DynamicEntity Footprints for read in Settings flow and Execution. 2. The UI format will be stripped out upon replication to DynamicEntity Footprints due to its redundancy and the Footprints data size limit, i.e. DE Footprints will only contain the internal format.
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether this Routine is enabled or not. If false, then this Routine can't be triggered by Voice.
    """

    google_preconfig_workflow_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="googlePreconfigWorkflowId"),
        pydantic.Field(
            alias="googlePreconfigWorkflowId",
            description='The unique identifier for a class of workflows. For example: * "sbr_001" => Away * "sbr_002" => Home * "category_template" => CUSTOM',
        ),
    ] = None
    """
    The unique identifier for a class of workflows. For example: * "sbr_001" => Away * "sbr_002" => Home * "category_template" => CUSTOM
    """

    language: typing.Optional[str] = None
    payload: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Internal format payload primarily for Routines team use.
    """

    security_level: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutineSecurityLevel],
        FieldMetadata(alias="securityLevel"),
        pydantic.Field(
            alias="securityLevel",
            description="The security level of the Structure Based Routine as determined by the most security-sensitive task.",
        ),
    ] = None
    """
    The security level of the Structure Based Routine as determined by the most security-sensitive task.
    """

    shared: typing.Optional[bool] = None
    storage_payload: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="storagePayload"),
        pydantic.Field(alias="storagePayload"),
    ] = None
    structure_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="structureId"), pydantic.Field(alias="structureId")
    ] = None
    triggers: typing.Optional[typing.List[AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutineTrigger]] = (
        pydantic.Field(default=None)
    )
    """
    Voice or event triggers.
    """

    type: typing.Optional[AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutineType] = None
    ui_payload: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="uiPayload"),
        pydantic.Field(alias="uiPayload", description="UI format payload primarily for external team use."),
    ] = None
    """
    UI format payload primarily for external team use.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
