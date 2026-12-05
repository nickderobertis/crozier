

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateThreadAndRunRequestModelOne(enum.StrEnum):
    GPT4O = "gpt-4o"
    GPT4O20241120 = "gpt-4o-2024-11-20"
    GPT4O20240806 = "gpt-4o-2024-08-06"
    GPT4O20240513 = "gpt-4o-2024-05-13"
    GPT4O_MINI = "gpt-4o-mini"
    GPT4O_MINI20240718 = "gpt-4o-mini-2024-07-18"
    GPT4TURBO = "gpt-4-turbo"
    GPT4TURBO20240409 = "gpt-4-turbo-2024-04-09"
    GPT40125PREVIEW = "gpt-4-0125-preview"
    GPT4TURBO_PREVIEW = "gpt-4-turbo-preview"
    GPT41106PREVIEW = "gpt-4-1106-preview"
    GPT4VISION_PREVIEW = "gpt-4-vision-preview"
    GPT4 = "gpt-4"
    GPT40314 = "gpt-4-0314"
    GPT40613 = "gpt-4-0613"
    GPT432K = "gpt-4-32k"
    GPT432K0314 = "gpt-4-32k-0314"
    GPT432K0613 = "gpt-4-32k-0613"
    GPT35TURBO = "gpt-3.5-turbo"
    GPT35TURBO16K = "gpt-3.5-turbo-16k"
    GPT35TURBO0613 = "gpt-3.5-turbo-0613"
    GPT35TURBO1106 = "gpt-3.5-turbo-1106"
    GPT35TURBO0125 = "gpt-3.5-turbo-0125"
    GPT35TURBO16K0613 = "gpt-3.5-turbo-16k-0613"

    def visit(
        self,
        gpt4o: typing.Callable[[], T_Result],
        gpt4o20241120: typing.Callable[[], T_Result],
        gpt4o20240806: typing.Callable[[], T_Result],
        gpt4o20240513: typing.Callable[[], T_Result],
        gpt4o_mini: typing.Callable[[], T_Result],
        gpt4o_mini20240718: typing.Callable[[], T_Result],
        gpt4turbo: typing.Callable[[], T_Result],
        gpt4turbo20240409: typing.Callable[[], T_Result],
        gpt40125preview: typing.Callable[[], T_Result],
        gpt4turbo_preview: typing.Callable[[], T_Result],
        gpt41106preview: typing.Callable[[], T_Result],
        gpt4vision_preview: typing.Callable[[], T_Result],
        gpt4: typing.Callable[[], T_Result],
        gpt40314: typing.Callable[[], T_Result],
        gpt40613: typing.Callable[[], T_Result],
        gpt432k: typing.Callable[[], T_Result],
        gpt432k0314: typing.Callable[[], T_Result],
        gpt432k0613: typing.Callable[[], T_Result],
        gpt35turbo: typing.Callable[[], T_Result],
        gpt35turbo16k: typing.Callable[[], T_Result],
        gpt35turbo0613: typing.Callable[[], T_Result],
        gpt35turbo1106: typing.Callable[[], T_Result],
        gpt35turbo0125: typing.Callable[[], T_Result],
        gpt35turbo16k0613: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateThreadAndRunRequestModelOne.GPT4O:
            return gpt4o()
        if self is CreateThreadAndRunRequestModelOne.GPT4O20241120:
            return gpt4o20241120()
        if self is CreateThreadAndRunRequestModelOne.GPT4O20240806:
            return gpt4o20240806()
        if self is CreateThreadAndRunRequestModelOne.GPT4O20240513:
            return gpt4o20240513()
        if self is CreateThreadAndRunRequestModelOne.GPT4O_MINI:
            return gpt4o_mini()
        if self is CreateThreadAndRunRequestModelOne.GPT4O_MINI20240718:
            return gpt4o_mini20240718()
        if self is CreateThreadAndRunRequestModelOne.GPT4TURBO:
            return gpt4turbo()
        if self is CreateThreadAndRunRequestModelOne.GPT4TURBO20240409:
            return gpt4turbo20240409()
        if self is CreateThreadAndRunRequestModelOne.GPT40125PREVIEW:
            return gpt40125preview()
        if self is CreateThreadAndRunRequestModelOne.GPT4TURBO_PREVIEW:
            return gpt4turbo_preview()
        if self is CreateThreadAndRunRequestModelOne.GPT41106PREVIEW:
            return gpt41106preview()
        if self is CreateThreadAndRunRequestModelOne.GPT4VISION_PREVIEW:
            return gpt4vision_preview()
        if self is CreateThreadAndRunRequestModelOne.GPT4:
            return gpt4()
        if self is CreateThreadAndRunRequestModelOne.GPT40314:
            return gpt40314()
        if self is CreateThreadAndRunRequestModelOne.GPT40613:
            return gpt40613()
        if self is CreateThreadAndRunRequestModelOne.GPT432K:
            return gpt432k()
        if self is CreateThreadAndRunRequestModelOne.GPT432K0314:
            return gpt432k0314()
        if self is CreateThreadAndRunRequestModelOne.GPT432K0613:
            return gpt432k0613()
        if self is CreateThreadAndRunRequestModelOne.GPT35TURBO:
            return gpt35turbo()
        if self is CreateThreadAndRunRequestModelOne.GPT35TURBO16K:
            return gpt35turbo16k()
        if self is CreateThreadAndRunRequestModelOne.GPT35TURBO0613:
            return gpt35turbo0613()
        if self is CreateThreadAndRunRequestModelOne.GPT35TURBO1106:
            return gpt35turbo1106()
        if self is CreateThreadAndRunRequestModelOne.GPT35TURBO0125:
            return gpt35turbo0125()
        if self is CreateThreadAndRunRequestModelOne.GPT35TURBO16K0613:
            return gpt35turbo16k0613()
