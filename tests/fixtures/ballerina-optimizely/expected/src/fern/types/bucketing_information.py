

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .bucketing_information_item import BucketingInformationItem


class BucketingInformation(UniversalBaseModel):
    account_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ID of the Account
    """

    bucketing_history: typing.Optional[typing.List[BucketingInformationItem]] = pydantic.Field(default=None)
    """
    Array of bucketing information items
    """

    visitor_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier of the visitor
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
