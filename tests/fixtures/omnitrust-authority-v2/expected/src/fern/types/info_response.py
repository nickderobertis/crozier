

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .endpoint_dto import EndpointDto
from .function_group_code import FunctionGroupCode


class InfoResponse(UniversalBaseModel):
    function_group_code: typing_extensions.Annotated[
        FunctionGroupCode,
        FieldMetadata(alias="functionGroupCode"),
        pydantic.Field(alias="functionGroupCode", description="Enumerated code of functional group"),
    ]
    """
    Enumerated code of functional group
    """

    kinds: typing.List[str] = pydantic.Field()
    """
    List of supported functional group kinds
    """

    end_points: typing_extensions.Annotated[
        typing.List[EndpointDto],
        FieldMetadata(alias="endPoints"),
        pydantic.Field(alias="endPoints", description="List of end points related to functional group"),
    ]
    """
    List of end points related to functional group
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
