

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .agent_report_type import AgentReportType
from .editor_report import EditorReport
from .fact_check_report import FactCheckReport
from .gatekeeper_verdict import GatekeeperVerdict
from .slop_report import SlopReport


class AgentReport(UniversalBaseModel):
    """
    One adjudicator's result, streamed the moment it lands. A concrete envelope (NOT a bare
    union) so codegen emits one stable type: `agentId` identifies which agent, and exactly ONE
    report field is populated (others null). The client merges it into its `ReviewBundle`.
    """

    agent_id: typing_extensions.Annotated[str, FieldMetadata(alias="agentId"), pydantic.Field(alias="agentId")]
    editor: typing.Optional[EditorReport] = None
    fact_check: typing_extensions.Annotated[
        typing.Optional[FactCheckReport], FieldMetadata(alias="factCheck"), pydantic.Field(alias="factCheck")
    ] = None
    gatekeeper: typing.Optional[GatekeeperVerdict] = None
    slop: typing.Optional[SlopReport] = None
    type: typing.Optional[AgentReportType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
