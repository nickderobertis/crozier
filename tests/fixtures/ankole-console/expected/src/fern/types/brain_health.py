

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .brain_health_context_pack import BrainHealthContextPack
from .brain_health_embeddings import BrainHealthEmbeddings
from .brain_health_models import BrainHealthModels
from .brain_health_signals import BrainHealthSignals
from .brain_health_skill_lessons import BrainHealthSkillLessons
from .json_value import JsonValue


class BrainHealth(UniversalBaseModel):
    channels_without_member_group: typing.List[str]
    config: typing.Dict[str, typing.Optional[JsonValue]] = pydantic.Field()
    """
    Per brain.* key: "ok", or {invalid: reason} for a broken stored row.
    """

    context_pack: BrainHealthContextPack = pydantic.Field()
    """
    Injection counters since this node booted.
    """

    embedding_signature: typing.Optional[JsonValue] = None
    embeddings: BrainHealthEmbeddings
    enabled: bool
    maintainer_agent_uid: typing.Optional[str] = None
    models: BrainHealthModels
    signals: BrainHealthSignals
    skill_lessons: BrainHealthSkillLessons = pydantic.Field()
    """
    Skill-lesson drift signals, all read from agent_skill_lessons.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
