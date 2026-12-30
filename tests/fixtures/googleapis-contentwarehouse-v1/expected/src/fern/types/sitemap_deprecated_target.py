

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SitemapDeprecatedTarget(UniversalBaseModel):
    deprecated_anchor: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="DEPRECATEDAnchor"), pydantic.Field(alias="DEPRECATEDAnchor")
    ] = None
    deprecated_running_anchor: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="DEPRECATEDRunningAnchor"),
        pydantic.Field(alias="DEPRECATEDRunningAnchor"),
    ] = None
    deprecated_title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="DEPRECATEDTitle"), pydantic.Field(alias="DEPRECATEDTitle")
    ] = None
    displaytitle: typing.Optional[str] = None
    score: typing.Optional[int] = pydantic.Field(default=None)
    """
    optional, exclude to save space
    """

    url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
