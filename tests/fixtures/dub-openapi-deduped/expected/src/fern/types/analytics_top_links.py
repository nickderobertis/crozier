

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AnalyticsTopLinks(UniversalBaseModel):
    link: str = pydantic.Field()
    """
    The unique ID of the short link
    """

    id: str = pydantic.Field()
    """
    The unique ID of the short link
    """

    domain: str = pydantic.Field()
    """
    The domain of the short link
    """

    key: str = pydantic.Field()
    """
    The key of the short link
    """

    short_link: typing_extensions.Annotated[
        str, FieldMetadata(alias="shortLink"), pydantic.Field(alias="shortLink", description="The short link URL")
    ]
    """
    The short link URL
    """

    url: str = pydantic.Field()
    """
    The destination URL of the short link
    """

    created_at: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="The creation timestamp of the short link"),
    ]
    """
    The creation timestamp of the short link
    """

    clicks: float = pydantic.Field()
    """
    The number of clicks from this link
    """

    leads: float = pydantic.Field()
    """
    The number of leads from this link
    """

    sales: float = pydantic.Field()
    """
    The number of sales from this link
    """

    sale_amount: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="saleAmount"),
        pydantic.Field(alias="saleAmount", description="The total amount of sales from this link, in cents"),
    ]
    """
    The total amount of sales from this link, in cents
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
