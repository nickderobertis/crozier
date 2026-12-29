

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .application_lists_result_inner import ApplicationListsResultInner


class ApplicationLists(UniversalBaseModel):
    """
    The application lists and number of application lists in the organization.
    """

    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of application lists in the organization.
    """

    result: typing.Optional[typing.List[ApplicationListsResultInner]] = pydantic.Field(default=None)
    """
    The application lists in the organization.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
