

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .clients_list_response_data_items_item import ClientsListResponseDataItemsItem
from .clients_list_response_data_pagination import ClientsListResponseDataPagination


class ClientsListResponseData(UniversalBaseModel):
    items: typing.List[ClientsListResponseDataItemsItem] = pydantic.Field()
    """
    Clients for the current page
    """

    pagination: ClientsListResponseDataPagination = pydantic.Field()
    """
    Pagination metadata
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
