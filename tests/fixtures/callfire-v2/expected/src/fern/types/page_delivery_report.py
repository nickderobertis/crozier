

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .delivery_report import DeliveryReport


class PageDeliveryReport(UniversalBaseModel):
    """
    ~
    """

    items: typing.Optional[typing.List[DeliveryReport]] = pydantic.Field(default=None)
    """
    ~
    """

    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    ~
    """

    offset: typing.Optional[int] = pydantic.Field(default=None)
    """
    ~
    """

    total_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalCount"), pydantic.Field(alias="totalCount", description="~")
    ] = None
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
