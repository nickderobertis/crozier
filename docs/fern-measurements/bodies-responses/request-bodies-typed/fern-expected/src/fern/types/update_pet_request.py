

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cat_skill import CatSkill


class Base(UniversalBaseModel):
    name: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class UpdatePetRequest_Cat(Base):
    """
    The pet to store.
    """

    pet_type: typing_extensions.Annotated[
        typing.Literal["cat"], FieldMetadata(alias="petType"), pydantic.Field(alias="petType")
    ] = "cat"
    skill: typing.Optional[CatSkill] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class UpdatePetRequest_Dog(Base):
    """
    The pet to store.
    """

    pet_type: typing_extensions.Annotated[
        typing.Literal["dog"], FieldMetadata(alias="petType"), pydantic.Field(alias="petType")
    ] = "dog"
    pack_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="packSize"), pydantic.Field(alias="packSize")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


UpdatePetRequest = typing_extensions.Annotated[
    typing.Union[UpdatePetRequest_Cat, UpdatePetRequest_Dog], pydantic.Field(discriminator="pet_type")
]
