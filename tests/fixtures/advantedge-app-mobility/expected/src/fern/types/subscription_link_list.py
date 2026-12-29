

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .subscription_link_list_links import SubscriptionLinkListLinks


class SubscriptionLinkList(UniversalBaseModel):
    links: typing_extensions.Annotated[
        SubscriptionLinkListLinks,
        FieldMetadata(alias="_links"),
        pydantic.Field(alias="_links", description="Hyperlinks related to the resource."),
    ]
    """
    Hyperlinks related to the resource.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
