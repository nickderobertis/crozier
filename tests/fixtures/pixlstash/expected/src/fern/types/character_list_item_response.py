

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CharacterListItemResponse(UniversalBaseModel):
    """
    A character in the list endpoint, annotated with reference-face presence.
    """

    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    extra_metadata: typing.Optional[str] = None
    reference_picture_set_id: typing.Optional[int] = None
    project_id: typing.Optional[int] = None
    has_reference_faces: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
