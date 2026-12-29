

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .target import Target


class Property(UniversalBaseModel):
    """
    A "property" refers to an attribute of a target. The value of a "property" can be checked using an "operator" object.
    """

    property_id: typing.Optional[int] = None
    type: typing.Optional[str] = None
    format: typing.Optional[str] = None
    group: typing.Optional[str] = None
    accessor: typing.Optional[typing.List[str]] = None
    category: typing.Optional[typing.List[str]] = None
    description: typing.Optional[typing.List[str]] = None
    description_short: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="descriptionShort"),
        pydantic.Field(alias="descriptionShort"),
    ] = None
    target: typing.Optional[Target] = None
    valid_operators: typing.Optional[typing.List[int]] = None
    sort_order: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="sortOrder"), pydantic.Field(alias="sortOrder")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
