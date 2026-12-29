

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tb_resource_info import TbResourceInfo


class PageDataTbResourceInfo(UniversalBaseModel):
    data: typing.Optional[typing.List[TbResourceInfo]] = pydantic.Field(default=None)
    """
    Array of the entities
    """

    total_pages: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalPages"),
        pydantic.Field(
            alias="totalPages",
            description="Total number of available pages. Calculated based on the 'pageSize' request parameter and total number of entities that match search criteria",
        ),
    ] = None
    """
    Total number of available pages. Calculated based on the 'pageSize' request parameter and total number of entities that match search criteria
    """

    total_elements: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalElements"),
        pydantic.Field(alias="totalElements", description="Total number of elements in all available pages"),
    ] = None
    """
    Total number of elements in all available pages
    """

    has_next: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasNext"),
        pydantic.Field(alias="hasNext", description="'false' value indicates the end of the result set"),
    ] = None
    """
    'false' value indicates the end of the result set
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
