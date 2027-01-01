

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TrackerConfigOverrides(UniversalBaseModel):
    anon: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="Anon"), pydantic.Field(alias="Anon")
    ] = None
    channel: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Channel"), pydantic.Field(alias="Channel")
    ] = None
    draft: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="Draft"), pydantic.Field(alias="Draft")
    ] = None
    mod_q: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="ModQ"), pydantic.Field(alias="ModQ")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
