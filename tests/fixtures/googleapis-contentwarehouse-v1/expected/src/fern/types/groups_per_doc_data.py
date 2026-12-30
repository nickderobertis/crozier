

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GroupsPerDocData(UniversalBaseModel):
    author_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="AuthorId"), pydantic.Field(alias="AuthorId")
    ] = None
    group_gaia_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="GroupGaiaId"), pydantic.Field(alias="GroupGaiaId")
    ] = None
    group_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="GroupId"),
        pydantic.Field(alias="GroupId", description="Legacy group mysql id."),
    ] = None
    """
    Legacy group mysql id.
    """

    thread_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ThreadId"), pydantic.Field(alias="ThreadId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
