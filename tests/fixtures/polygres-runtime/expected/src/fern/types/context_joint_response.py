

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .context_joint_response_mode import ContextJointResponseMode
from .context_joint_result import ContextJointResult
from .context_warning import ContextWarning
from .joint_fusion_metadata import JointFusionMetadata
from .joint_trace import JointTrace
from .ranked_collection import RankedCollection


class ContextJointResponse(UniversalBaseModel):
    collection: RankedCollection
    fusion: JointFusionMetadata
    mode: ContextJointResponseMode
    request_id: str
    results: typing.List[ContextJointResult]
    trace: JointTrace
    warnings: typing.List[ContextWarning]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
