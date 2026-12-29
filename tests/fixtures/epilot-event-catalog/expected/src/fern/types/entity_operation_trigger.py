

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .entity_operation_trigger_operation_item import EntityOperationTriggerOperationItem
from .purpose_filter_snapshot import PurposeFilterSnapshot


class EntityOperationTrigger(UniversalBaseModel):
    """
    Configuration for triggering an event based on entity operations.

    When an entity operation matches the configured criteria, the event will be triggered.
    - On createEntity: the attribute must be present in the entity payload
    - On updateEntity: the attribute must be in diff.added, diff.updated, or diff.deleted
    - On deleteEntity: the event triggers when the entity is deleted (attributes not checked)
    """

    operation: typing.List[EntityOperationTriggerOperationItem] = pydantic.Field()
    """
    List of entity operations that can trigger this event
    """

    schema_: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="schema"),
        pydantic.Field(alias="schema", description="List of entity schema slugs that can trigger this event"),
    ]
    """
    List of entity schema slugs that can trigger this event
    """

    attribute: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Optional list of entity attributes to track for changes.
    If specified, the event only triggers when these attributes are affected.
    - On createEntity: attribute must be defined in the entity payload
    - On updateEntity: attribute must be in diff.added, diff.updated, or diff.deleted
    If not specified, all changes to matching entities will trigger the event.
    Derived built-in triggers retain every inherited attribute; additions are OR alternatives.
    An inherited unfiltered trigger cannot be narrowed by adding attribute filters.
    """

    purpose: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Optional list of purpose names to filter by.
    The entity must have at least one matching purpose in its _purpose array.
    Purpose names are matched against the taxonomy classification names (e.g., "Kündigung", "Umzug/Auszug").
    For custom events, names are allowed only when inherited unchanged from the actual
    pinned built-in lineage version. New purposes must use stable purpose_filters IDs.
    Names and stable IDs are OR alternatives; operation/schema/attribute conditions still apply.
    If neither purpose nor purpose_filters is specified, the event triggers regardless of purpose.
    """

    purpose_filters: typing.Optional[typing.List[PurposeFilterSnapshot]] = pydantic.Field(default=None)
    """
    Stable purpose IDs plus immutable display-name snapshots for custom events. Additive to inherited purpose names (OR). Inherited unfiltered triggers cannot be narrowed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
