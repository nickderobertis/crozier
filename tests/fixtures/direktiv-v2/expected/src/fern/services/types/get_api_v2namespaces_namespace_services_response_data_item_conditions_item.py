

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetApiV2NamespacesNamespaceServicesResponseDataItemConditionsItem(UniversalBaseModel):
    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    name of the check
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    can be 'True', 'False' or 'Unknown'
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    human readable message about the reason of this condition - can be empty
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
