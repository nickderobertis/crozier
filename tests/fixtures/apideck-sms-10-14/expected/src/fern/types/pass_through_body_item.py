

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pass_through_body_item_extend_paths_item import PassThroughBodyItemExtendPathsItem


class PassThroughBodyItem(UniversalBaseModel):
    service_id: str = pydantic.Field()
    """
    Identifier for the service to which this pass_through should be applied.
    """

    operation_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional identifier for a workflow operation to which this pass_through should be applied. This is useful for Unify calls that are making more than one downstream request.
    """

    extend_object: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Simple object allowing any properties for direct extension.
    """

    extend_paths: typing.Optional[typing.List[PassThroughBodyItemExtendPathsItem]] = pydantic.Field(default=None)
    """
    Array of objects for structured data modifications via paths.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
