

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .publication_mount import PublicationMount
from .publication_revision_service_v1mode import PublicationRevisionServiceV1Mode


class PublicationRevisionServiceV1(UniversalBaseModel):
    """
    Immutable public service interface and access declaration. It excludes provider-private mount bindings and verification inputs. Capabilities are the effective sorted set, including mount-derived access declarations, and mirror the linked signed offer.
    """

    project_id: typing.Optional[str] = None
    summary: typing.Optional[str] = pydantic.Field(default=None)
    """
    At most 16 KiB when UTF-8 encoded.
    """

    starter: typing.Optional[str] = pydantic.Field(default=None)
    """
    At most 16 KiB when UTF-8 encoded.
    """

    source_kind: str
    entrypoint_kind: str
    entrypoint: str
    contract_version: str
    mode: PublicationRevisionServiceV1Mode
    mounts: typing.Optional[typing.List[PublicationMount]] = pydantic.Field(default=None)
    """
    Handles are unique and provider-owned bindings are absent.
    """

    capabilities: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Sorted, unique capability strings; each is at most 128 bytes.
    """

    input_schema: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    Optional JSON Schema, capped at 64 KiB of canonical JSON.
    """

    output_schema: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    Optional JSON Schema, capped at 64 KiB of canonical JSON.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
