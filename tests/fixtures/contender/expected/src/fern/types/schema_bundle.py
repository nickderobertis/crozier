

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .admin_status import AdminStatus
from .agent_done import AgentDone
from .agent_failure import AgentFailure
from .agent_progress import AgentProgress
from .agent_report import AgentReport
from .agent_started import AgentStarted
from .application import Application
from .apply_feedback_request import ApplyFeedbackRequest
from .editor_report import EditorReport
from .fact_check_report import FactCheckReport
from .gatekeeper_verdict import GatekeeperVerdict
from .job_spec import JobSpec
from .master_profile import MasterProfile
from .membership import Membership
from .provider_key_status import ProviderKeyStatus
from .provider_model_status import ProviderModelStatus
from .review_bundle import ReviewBundle
from .review_request import ReviewRequest
from .run_done import RunDone
from .slop_report import SlopReport
from .sync_models_response import SyncModelsResponse
from .tailored_cv import TailoredCv
from .thread import Thread
from .workspace import Workspace


class SchemaBundle(UniversalBaseModel):
    """
    Not a runtime payload — a codegen anchor that pins every model into the OpenAPI document.
    """

    admin_status: typing_extensions.Annotated[
        AdminStatus, FieldMetadata(alias="adminStatus"), pydantic.Field(alias="adminStatus")
    ]
    agent_done: typing_extensions.Annotated[
        AgentDone, FieldMetadata(alias="agentDone"), pydantic.Field(alias="agentDone")
    ]
    agent_failure: typing_extensions.Annotated[
        AgentFailure, FieldMetadata(alias="agentFailure"), pydantic.Field(alias="agentFailure")
    ]
    agent_progress: typing_extensions.Annotated[
        AgentProgress, FieldMetadata(alias="agentProgress"), pydantic.Field(alias="agentProgress")
    ]
    agent_report: typing_extensions.Annotated[
        AgentReport, FieldMetadata(alias="agentReport"), pydantic.Field(alias="agentReport")
    ]
    agent_started: typing_extensions.Annotated[
        AgentStarted, FieldMetadata(alias="agentStarted"), pydantic.Field(alias="agentStarted")
    ]
    application: Application
    apply_feedback_request: typing_extensions.Annotated[
        ApplyFeedbackRequest, FieldMetadata(alias="applyFeedbackRequest"), pydantic.Field(alias="applyFeedbackRequest")
    ]
    editor_report: typing_extensions.Annotated[
        EditorReport, FieldMetadata(alias="editorReport"), pydantic.Field(alias="editorReport")
    ]
    fact_check_report: typing_extensions.Annotated[
        FactCheckReport, FieldMetadata(alias="factCheckReport"), pydantic.Field(alias="factCheckReport")
    ]
    gatekeeper_verdict: typing_extensions.Annotated[
        GatekeeperVerdict, FieldMetadata(alias="gatekeeperVerdict"), pydantic.Field(alias="gatekeeperVerdict")
    ]
    job_spec: typing_extensions.Annotated[JobSpec, FieldMetadata(alias="jobSpec"), pydantic.Field(alias="jobSpec")]
    master_profile: typing_extensions.Annotated[
        MasterProfile, FieldMetadata(alias="masterProfile"), pydantic.Field(alias="masterProfile")
    ]
    membership: Membership
    provider_key_status: typing_extensions.Annotated[
        ProviderKeyStatus, FieldMetadata(alias="providerKeyStatus"), pydantic.Field(alias="providerKeyStatus")
    ]
    provider_model_status: typing_extensions.Annotated[
        ProviderModelStatus, FieldMetadata(alias="providerModelStatus"), pydantic.Field(alias="providerModelStatus")
    ]
    review_bundle: typing_extensions.Annotated[
        ReviewBundle, FieldMetadata(alias="reviewBundle"), pydantic.Field(alias="reviewBundle")
    ]
    review_request: typing_extensions.Annotated[
        ReviewRequest, FieldMetadata(alias="reviewRequest"), pydantic.Field(alias="reviewRequest")
    ]
    run_done: typing_extensions.Annotated[RunDone, FieldMetadata(alias="runDone"), pydantic.Field(alias="runDone")]
    slop_report: typing_extensions.Annotated[
        SlopReport, FieldMetadata(alias="slopReport"), pydantic.Field(alias="slopReport")
    ]
    sync_models_response: typing_extensions.Annotated[
        SyncModelsResponse, FieldMetadata(alias="syncModelsResponse"), pydantic.Field(alias="syncModelsResponse")
    ]
    tailored_cv: typing_extensions.Annotated[
        TailoredCv, FieldMetadata(alias="tailoredCv"), pydantic.Field(alias="tailoredCv")
    ]
    thread: Thread
    workspace: Workspace

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
