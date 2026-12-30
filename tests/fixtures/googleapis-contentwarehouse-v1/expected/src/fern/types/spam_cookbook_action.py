

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SpamCookbookAction(UniversalBaseModel):
    """
    This protocol buffer indicates actions that we take based on Cookbook recipes (see http://cookbook/) matching a particular document.
    """

    drop_in_serving: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="dropInServing"), pydantic.Field(alias="dropInServing")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
