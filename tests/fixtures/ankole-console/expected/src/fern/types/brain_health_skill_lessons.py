

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BrainHealthSkillLessons(UniversalBaseModel):
    """
    Skill-lesson drift signals, all read from agent_skill_lessons.
    """

    active_per_agent: typing.Optional[typing.Dict[str, int]] = None
    added_last7d: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="added_last_7d"), pydantic.Field(alias="added_last_7d")
    ] = None
    enabled: typing.Optional[bool] = None
    oldest_active_days: typing.Optional[int] = None
    retired_last7d: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, int]],
        FieldMetadata(alias="retired_last_7d"),
        pydantic.Field(alias="retired_last_7d"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
