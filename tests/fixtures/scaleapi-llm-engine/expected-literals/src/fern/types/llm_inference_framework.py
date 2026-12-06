

import typing

LlmInferenceFramework = typing.Union[
    typing.Literal["deepspeed", "text_generation_inference", "vllm", "lightllm", "tensorrt_llm", "sglang"], typing.Any
]
