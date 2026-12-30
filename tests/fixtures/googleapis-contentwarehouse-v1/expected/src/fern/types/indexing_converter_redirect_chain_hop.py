

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_converter_redirect_params import IndexingConverterRedirectParams


class IndexingConverterRedirectChainHop(UniversalBaseModel):
    """
    NOLINT
    """

    params: typing.Optional[IndexingConverterRedirectParams] = None
    raw_target: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawTarget"),
        pydantic.Field(
            alias="rawTarget",
            description="Redirect target with fragment. This field is populated only if there was a fragment.",
        ),
    ] = None
    """
    Redirect target with fragment. This field is populated only if there was a fragment.
    """

    target: typing.Optional[str] = pydantic.Field(default=None)
    """
    Redirect target URL and params of the current hop in the redirect chain.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
