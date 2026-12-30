

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefForwardingUrls(UniversalBaseModel):
    """
    Submessage for forwarding urls in DocumentMetadata.
    """

    forwarding_url: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="forwardingUrl"),
        pydantic.Field(
            alias="forwardingUrl", description="Urls that forward to this url. Used for url -> topical entity entries."
        ),
    ] = None
    """
    Urls that forward to this url. Used for url -> topical entity entries.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
