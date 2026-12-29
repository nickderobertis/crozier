

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EventTeamCreatedProperties(UniversalBaseModel):
    team_id: typing_extensions.Annotated[str, FieldMetadata(alias="teamID"), pydantic.Field(alias="teamID")]
    creator_session_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="creatorSessionID"), pydantic.Field(alias="creatorSessionID")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
