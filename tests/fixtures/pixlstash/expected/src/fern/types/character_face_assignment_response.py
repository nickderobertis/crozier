

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CharacterFaceAssignmentResponse(UniversalBaseModel):
    """
    Result of assigning or unassigning faces for a character.
    """

    status: str
    face_ids: typing.Optional[typing.List[int]] = None
    character_id: int
    already_assigned_ids: typing.Optional[typing.List[int]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
