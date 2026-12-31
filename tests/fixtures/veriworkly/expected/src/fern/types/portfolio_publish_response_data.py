

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .portfolio_publication_record import PortfolioPublicationRecord


class PortfolioPublishResponseData(PortfolioPublicationRecord):
    public_url: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="publicUrl"),
        pydantic.Field(
            alias="publicUrl",
            description="`https://{subdomain}.veriworkly.com` in production, or\n`http://{subdomain}.localhost:3004` in development. Added by the publish endpoint\nonly — it is not a stored column.",
        ),
    ]
    """
    `https://{subdomain}.veriworkly.com` in production, or
    `http://{subdomain}.localhost:3004` in development. Added by the publish endpoint
    only — it is not a stored column.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
