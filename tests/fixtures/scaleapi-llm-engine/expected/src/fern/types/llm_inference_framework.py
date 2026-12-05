

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LlmInferenceFramework(enum.StrEnum):
    DEEPSPEED = "deepspeed"
    TEXT_GENERATION_INFERENCE = "text_generation_inference"
    VLLM = "vllm"
    LIGHTLLM = "lightllm"
    TENSORRT_LLM = "tensorrt_llm"
    SGLANG = "sglang"

    def visit(
        self,
        deepspeed: typing.Callable[[], T_Result],
        text_generation_inference: typing.Callable[[], T_Result],
        vllm: typing.Callable[[], T_Result],
        lightllm: typing.Callable[[], T_Result],
        tensorrt_llm: typing.Callable[[], T_Result],
        sglang: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LlmInferenceFramework.DEEPSPEED:
            return deepspeed()
        if self is LlmInferenceFramework.TEXT_GENERATION_INFERENCE:
            return text_generation_inference()
        if self is LlmInferenceFramework.VLLM:
            return vllm()
        if self is LlmInferenceFramework.LIGHTLLM:
            return lightllm()
        if self is LlmInferenceFramework.TENSORRT_LLM:
            return tensorrt_llm()
        if self is LlmInferenceFramework.SGLANG:
            return sglang()
