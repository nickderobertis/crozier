

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CharacterMembershipResponse(UniversalBaseModel):
    """
    Batch character membership lookup result.
    """

    character_assignments: typing.Optional[typing.Dict[str, typing.List[int]]] = None
    pictures_with_faces: typing.Optional[typing.List[int]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
