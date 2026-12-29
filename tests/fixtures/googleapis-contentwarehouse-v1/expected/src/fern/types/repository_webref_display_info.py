

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_display_name import RepositoryWebrefDisplayName


class RepositoryWebrefDisplayInfo(UniversalBaseModel):
    """
    Information that can be used to display the entity (e.g. title, image...).
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefDisplayName]],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="Per language display name from reliable sources."),
    ] = None
    """
    Per language display name from reliable sources.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
