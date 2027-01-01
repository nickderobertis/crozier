

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .blueprint_resource import BlueprintResource


class SuggestBlueprintResourcesResponse(UniversalBaseModel):
    resources: typing.List[BlueprintResource] = pydantic.Field()
    """
    Suggested resources to add. All marked is_root so the caller can request transitive dependency resolution.
    """

    suggested_blueprint_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Short title derived from the prompt. Useful when the caller is
    creating a new blueprint as a result of the suggestion — saves the
    user from naming it themselves.
    """

    explanation: typing.Optional[str] = pydantic.Field(default=None)
    """
    Short human-readable summary of what was matched and why.
    """

    add_dependencies_recommended: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Hint to the caller: persist via bulkAddBlueprintResources with
    ?add_dependencies=true so anchor resources (journeys, workflows)
    pull their transitive dependencies.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
