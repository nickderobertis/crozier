

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AgentFailure(UniversalBaseModel):
    """
    One adjudicator that RAN and degraded (provider refusal / truncation / parse-fail / API
    error). Distinct from a null report field, which means the agent didn't apply (e.g. a no-job
    draft has no posting → `gatekeeper`/`editor` are null, with no failure). Surfacing the failure
    explicitly is invariant 5 ("surface refusal/truncation/parse-fail loudly") on the blocking arm,
    which has no SSE `AgentDone(ok=false)` to carry it.
    """

    agent_id: typing_extensions.Annotated[str, FieldMetadata(alias="agentId"), pydantic.Field(alias="agentId")]
    detail: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
