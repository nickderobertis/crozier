

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleAnalytics(UniversalBaseModel):
    """
    Google Analytics for Call Tracking
    """

    category: typing.Optional[str] = pydantic.Field(default=None)
    """
    A category to group. For example: Sales or Support
    """

    domain: typing.Optional[str] = pydantic.Field(default=None)
    """
    A domain name for analytics
    """

    google_account_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="googleAccountId"),
        pydantic.Field(alias="googleAccountId", description="An id of a Google account, example: UA-XXXXX-2X"),
    ] = None
    """
    An id of a Google account, example: UA-XXXXX-2X
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
