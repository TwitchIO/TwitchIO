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

import msgspec


__all__ = (
    "GoalBeginEvent",
    "GoalEndEvent",
    "GoalProgressEvent",
)


class GoalBeginEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    type: str
    description: str
    current_amount: int
    target_amount: int
    started_at: str


class GoalEndEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    type: str
    description: str
    is_achieved: bool
    current_amount: int
    target_amount: int
    started_at: str
    ended_at: str


class GoalProgressEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    type: str
    description: str
    current_amount: int
    target_amount: int
    started_at: str
