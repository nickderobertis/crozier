

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_converter_redirect_params_type import IndexingConverterRedirectParamsType


class IndexingConverterRedirectParams(UniversalBaseModel):
    """
    If we detect any server or content based redirect, we will store the characteristics in this message.
    """

    delay: typing.Optional[int] = pydantic.Field(default=None)
    """
    The time difference between page loading and redirect occurrence. When missing, it means the redirect happens immediately (i.e. delay = 0). In seconds.
    """

    frame_target_denies_framing: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="frameTargetDeniesFraming"),
        pydantic.Field(
            alias="frameTargetDeniesFraming",
            description='Populated for SINGLE_FRAME and SINGLE_IFRAME redirects only and indicates that the target url requested not to be framed, by virtue of using the "X-Frame-Options" HTTP header.',
        ),
    ] = None
    """
    Populated for SINGLE_FRAME and SINGLE_IFRAME redirects only and indicates that the target url requested not to be framed, by virtue of using the "X-Frame-Options" HTTP header.
    """

    is_download: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDownload"),
        pydantic.Field(
            alias="isDownload",
            description='Indicates corresponding redirect is a download. This field is only set when rendering redirect chain is used. This field represents the value of corresponding "RedirectEvent.target_content_downloaded" field.',
        ),
    ] = None
    """
    Indicates corresponding redirect is a download. This field is only set when rendering redirect chain is used. This field represents the value of corresponding "RedirectEvent.target_content_downloaded" field.
    """

    is_rendering_redirect: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isRenderingRedirect"),
        pydantic.Field(
            alias="isRenderingRedirect",
            description="Indicates corresponding redirect is from rendering if set to true.",
        ),
    ] = None
    """
    Indicates corresponding redirect is from rendering if set to true.
    """

    meta_redirect_from_trawler: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="metaRedirectFromTrawler"),
        pydantic.Field(
            alias="metaRedirectFromTrawler",
            description="If set, it means that the redirect of type META was detected by Trawler (as opposed to the content processor.) Only makes sense when type is META.",
        ),
    ] = None
    """
    If set, it means that the redirect of type META was detected by Trawler (as opposed to the content processor.) Only makes sense when type is META.
    """

    type: typing.Optional[IndexingConverterRedirectParamsType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
