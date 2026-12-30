

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CompositeDocAlternateName(UniversalBaseModel):
    """
    Alternate names are some urls that we would like to associate with documents in addition to canonicals. Sometimes we may want to serve these alternatenames instead of canonicals. Alternames in CompositeDoc should come from WebMirror pipeline.
    """

    url: typing_extensions.Annotated[typing.Optional[str], FieldMetadata(alias="Url"), pydantic.Field(alias="Url")] = (
        None
    )
    url_encoding: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="UrlEncoding"),
        pydantic.Field(alias="UrlEncoding", description="See webutil/urlencoding"),
    ] = None
    """
    See webutil/urlencoding
    """

    ecn_fp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ecnFp"),
        pydantic.Field(
            alias="ecnFp", description="Fp96 of webmirror equivalence class as of last time this was exported."
        ),
    ] = None
    """
    Fp96 of webmirror equivalence class as of last time this was exported.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
