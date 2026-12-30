

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ScienceCitationAccessUrl(UniversalBaseModel):
    """
    User-defined URL and its last access data for citation manager.
    """

    access_day: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="AccessDay"), pydantic.Field(alias="AccessDay")
    ] = None
    access_month: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="AccessMonth"),
        pydantic.Field(alias="AccessMonth", description="AccessMonth is a zero-indexed field (0 is January)."),
    ] = None
    """
    AccessMonth is a zero-indexed field (0 is January).
    """

    access_year: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="AccessYear"), pydantic.Field(alias="AccessYear")
    ] = None
    url_str: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="UrlStr"), pydantic.Field(alias="UrlStr")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
