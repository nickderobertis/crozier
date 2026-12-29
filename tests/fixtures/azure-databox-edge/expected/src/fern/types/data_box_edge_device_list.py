

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .data_box_edge_device import DataBoxEdgeDevice


class DataBoxEdgeDeviceList(UniversalBaseModel):
    """
    The collection of Data Box Edge/Gateway devices.
    """

    next_link: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextLink"),
        pydantic.Field(alias="nextLink", description="Link to the next set of results."),
    ] = None
    """
    Link to the next set of results.
    """

    value: typing.Optional[typing.List[DataBoxEdgeDevice]] = pydantic.Field(default=None)
    """
    The list of Data Box Edge/Gateway devices.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
