"""MIT License

Copyright (c) 2025 - Present Evie. P., Chillymosh and TwitchIO

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

from typing import TYPE_CHECKING, override

from .base import IdentifiableBaseModel, model_transform


if TYPE_CHECKING:
    from ..spec.api.ccls import GetContentClassificationLabelsResponseData


__all__ = ("ContentClassificationLabel",)


@model_transform()
class ContentClassificationLabel(IdentifiableBaseModel):
    """A Content Classification Label (CCL), which warns viewers about content in a stream.

    Attributes
    ----------
    id: str
        The ID of the label, such as ``"ProfanityVulgarity"``. This is not localized.
    name: str
        The localized name of the label.
    description: str
        The localized description of the label.
    """

    __slots__ = ("description", "id", "name")
    __id_kind__ = "ContentClassificationLabel"

    def __init__(self, data: GetContentClassificationLabelsResponseData) -> None:
        self.id: str = data.id
        self.name: str = data.name
        self.description: str = data.description

    @override
    def __repr__(self) -> str:
        return f"ContentClassificationLabel(id={self.id}, name={self.name})"
