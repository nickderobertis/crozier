

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MediaEtag(UniversalBaseModel):
    revision: int = pydantic.Field()
    """
    Bumps on every progress/play write.
    """

    library_etag: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="libraryEtag"),
        pydantic.Field(alias="libraryEtag", description="Bumps on every library index change."),
    ]
    """
    Bumps on every library index change.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
