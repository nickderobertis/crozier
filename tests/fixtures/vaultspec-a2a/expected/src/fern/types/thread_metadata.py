

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .context_ref import ContextRef


class ThreadMetadata(UniversalBaseModel):
    """
    Provenance and context attached to an orchestration thread.
    """

    nickname: typing.Optional[str] = None
    workspace_root: str
    source_repo: typing.Optional[str] = None
    source_branch: typing.Optional[str] = None
    callee: typing.Optional[str] = None
    feature_tag: typing.Optional[str] = None
    context_refs: typing.Optional[typing.List[ContextRef]] = None
    feedback_batch_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
