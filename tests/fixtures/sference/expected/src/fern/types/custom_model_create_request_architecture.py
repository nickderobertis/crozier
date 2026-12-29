

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CustomModelCreateRequestArchitecture(enum.StrEnum):
    QWEN = "qwen"
    LLAMA = "llama"
    KIMI = "kimi"
    GLM = "glm"
    DEEPSEEK = "deepseek"
    MINIMAX = "minimax"
    GEMMA = "gemma"
    GPT_OSS = "gpt_oss"
    CUSTOM = "custom"

    def visit(
        self,
        qwen: typing.Callable[[], T_Result],
        llama: typing.Callable[[], T_Result],
        kimi: typing.Callable[[], T_Result],
        glm: typing.Callable[[], T_Result],
        deepseek: typing.Callable[[], T_Result],
        minimax: typing.Callable[[], T_Result],
        gemma: typing.Callable[[], T_Result],
        gpt_oss: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CustomModelCreateRequestArchitecture.QWEN:
            return qwen()
        if self is CustomModelCreateRequestArchitecture.LLAMA:
            return llama()
        if self is CustomModelCreateRequestArchitecture.KIMI:
            return kimi()
        if self is CustomModelCreateRequestArchitecture.GLM:
            return glm()
        if self is CustomModelCreateRequestArchitecture.DEEPSEEK:
            return deepseek()
        if self is CustomModelCreateRequestArchitecture.MINIMAX:
            return minimax()
        if self is CustomModelCreateRequestArchitecture.GEMMA:
            return gemma()
        if self is CustomModelCreateRequestArchitecture.GPT_OSS:
            return gpt_oss()
        if self is CustomModelCreateRequestArchitecture.CUSTOM:
            return custom()
