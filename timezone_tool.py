"""Timezone utilities for the Country Relocation & Culture Guide.

Accepts UTC offsets such as 'UTC+05:30' and IANA names such as
'Africa/Lagos' or 'Europe/London'. IANA names account for daylight saving time.
"""
import re
from datetime import datetime, timedelta, timezone as datetime_timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

_OFFSET_PATTERN = re.compile(r"^UTC([+-])(\d{2}):(\d{2})$")
UTC_PATTERN = re.compile(r"^UTC$", re.IGNORECASE)


def _get_timezone(zone):
    """Return a tzinfo object or raise ValueError for an invalid timezone."""
    if not isinstance(zone, str) or not zone.strip():
        raise ValueError("Timezone must be a non-empty string.")

    zone = zone.strip()
    if UTC_PATTERN.fullmatch(zone):
        return datetime_timezone.utc

    match = _OFFSET_PATTERN.fullmatch(zone)
    if match:
        sign_text, hours_text, minutes_text = match.groups()
        hours = int(hours_text)
        minutes = int(minutes_text)

        if hours > 14 or minutes > 59 or (hours == 14 and minutes != 0):
            raise ValueError(
                "UTC offset must be between UTC-14:00 and UTC+14:00."
            )

        total_minutes = hours * 60 + minutes
        if sign_text == "-":
            total_minutes *= -1
        return datetime_timezone(timedelta(minutes=total_minutes))

    # Also accept IANA timezone names, e.g. Africa/Lagos.
    try:
        return ZoneInfo(zone)
    except (ZoneInfoNotFoundError, ValueError, TypeError) as error:
        raise ValueError(
            f"Invalid timezone '{zone}'. Use UTC±HH:MM or a valid IANA name."
        ) from error


def to_hours(zone):
    """Convert a fixed UTC offset to hours (e.g. UTC+05:30 -> 5.5).

    For IANA zones, returns the current offset in hours because it can change
    with daylight saving time. Kept for compatibility with the starter file.
    """
    tz = _get_timezone(zone)
    now = datetime.now(tz)
    offset = now.utcoffset()
    return offset.total_seconds() / 3600


def local_time(zone):
    """Return the current local time in HH:MM format for the given zone."""
    tz = _get_timezone(zone)
    return datetime.now(tz).strftime("%H:%M")


def time_difference(first_zone, second_zone):
    """Describe how far the second timezone is ahead of/behind the first.

    The comparison uses the current date and time, so IANA zones correctly
    reflect daylight saving time where applicable.
    """
    first_tz = _get_timezone(first_zone)
    second_tz = _get_timezone(second_zone)

    now_utc = datetime.now(datetime_timezone.utc)
    first_offset = now_utc.astimezone(first_tz).utcoffset()
    second_offset = now_utc.astimezone(second_tz).utcoffset()
    difference_minutes = int(
        (second_offset - first_offset).total_seconds() // 60
    )

    if difference_minutes == 0:
        return "Both places have the same time."

    direction = "ahead of" if difference_minutes > 0 else "behind"
    absolute_minutes = abs(difference_minutes)
    hours, minutes = divmod(absolute_minutes, 60)

    if minutes == 0:
        amount = f"{hours} hour(s)"
    elif hours == 0:
        amount = f"{minutes} minute(s)"
    else:
        amount = f"{hours} hour(s) {minutes} minute(s)"

    return f"{second_zone} is {amount} {direction} {first_zone}."


if __name__ == "__main__":
    print(time_difference("UTC+01:00", "UTC-05:00"))
    print(time_difference("UTC", "UTC+05:30"))
    print(time_difference("Africa/Lagos", "Europe/London"))
    print("Nigeria local time:", local_time("Africa/Lagos"))
