

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CloudNotionPageDataSource(UniversalBaseModel):
    supports_access_control: typing.Optional[bool] = None
    integration_token: str = pydantic.Field()
    """
    The integration token to use for authentication.
    """

    database_ids: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Notion Database Id to read content from.
    """

    page_ids: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Page ID's of the Notion to read from.
    """

    class_name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
