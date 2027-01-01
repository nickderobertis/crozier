

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .workload_spec_oci_wasm_submission import WorkloadSpecOciWasmSubmission
from .workload_spec_wasm_submission import WorkloadSpecWasmSubmission


class WorkloadSpec_Execution(UniversalBaseModel):
    """
    Polymorphic workload specification used in quote and deal requests. Discriminated by the `kind` field. The most common variants are shown; all variants are tagged with `"kind"` in the serialized JSON.
    """

    kind: typing.Literal["execution"] = "execution"
    execution: typing.Dict[str, typing.Any]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class WorkloadSpec_Wasm(UniversalBaseModel):
    """
    Polymorphic workload specification used in quote and deal requests. Discriminated by the `kind` field. The most common variants are shown; all variants are tagged with `"kind"` in the serialized JSON.
    """

    kind: typing.Literal["wasm"] = "wasm"
    submission: WorkloadSpecWasmSubmission

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class WorkloadSpec_OciWasm(UniversalBaseModel):
    """
    Polymorphic workload specification used in quote and deal requests. Discriminated by the `kind` field. The most common variants are shown; all variants are tagged with `"kind"` in the serialized JSON.
    """

    kind: typing.Literal["oci_wasm"] = "oci_wasm"
    submission: WorkloadSpecOciWasmSubmission

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class WorkloadSpec_EventsQuery(UniversalBaseModel):
    """
    Polymorphic workload specification used in quote and deal requests. Discriminated by the `kind` field. The most common variants are shown; all variants are tagged with `"kind"` in the serialized JSON.
    """

    kind: typing.Literal["events_query"] = "events_query"
    kinds: typing.List[str]
    limit: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class WorkloadSpec_ConfidentialService(UniversalBaseModel):
    """
    Polymorphic workload specification used in quote and deal requests. Discriminated by the `kind` field. The most common variants are shown; all variants are tagged with `"kind"` in the serialized JSON.
    """

    kind: typing.Literal["confidential_service"] = "confidential_service"
    confidential_session_hash: str
    service_id: str
    request_envelope: typing.Dict[str, typing.Any]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


WorkloadSpec = typing_extensions.Annotated[
    typing.Union[
        WorkloadSpec_Execution,
        WorkloadSpec_Wasm,
        WorkloadSpec_OciWasm,
        WorkloadSpec_EventsQuery,
        WorkloadSpec_ConfidentialService,
    ],
    pydantic.Field(discriminator="kind"),
]
