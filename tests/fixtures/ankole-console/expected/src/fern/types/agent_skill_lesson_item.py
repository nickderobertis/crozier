

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .agent_skill_lesson_item_author_kind import AgentSkillLessonItemAuthorKind
from .agent_skill_lesson_item_retire_reason import AgentSkillLessonItemRetireReason


class AgentSkillLessonItem(UniversalBaseModel):
    agent_plugin_id: typing.Optional[str] = None
    author_kind: AgentSkillLessonItemAuthorKind
    author_uid: typing.Optional[str] = None
    checked_release: typing.Optional[str] = None
    content: str
    created_at: dt.datetime
    description: typing.Optional[str] = None
    effective_enabled: bool
    evidence_job_ids: typing.List[int]
    id: str
    retire_reason: typing.Optional[AgentSkillLessonItemRetireReason] = None
    retired_at: typing.Optional[dt.datetime] = None
    review_after: typing.Optional[dt.datetime] = None
    skill_name: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
