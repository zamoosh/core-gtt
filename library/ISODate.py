from colorful_logging import color_print
from rest_framework import serializers
import datetime

ISODATE_FORMAT = "%Y-%m-%dT%H:%M:%S.%f%z"
Z_ISODATE_FORMAT = "%Y-%m-%dT%H:%M:%S%z"
Z_ISODATE_FORMAT_ENDING_Z = "%Y-%m-%dT%H:%M:%S%zZ"
Z_ISODATE_FORMAT_ENDING_Z_MICROSECONDS = "%Y-%m-%dT%H:%M:%S.%fZ"
SHORT_ISODATE_FORMAT = "%Y-%m-%dT%H:%M:%S"
SHORT_ISODATE_FORMAT_ENDING_Z = "%Y-%m-%dT%H:%M:%SZ"
SIMPLE_DATE_FORMAT = "%Y-%m-%d"


def iso_to_datetime(string_date: str) -> datetime.datetime | None:
    """
    *** IMPORTANT ***
        - This method only accept 'ISODate format'

    This function takes string datetime and tris to convert to 'datetime' obj, and return it.
    Returns 'None' if the string datetime is incorrect.

    Parameters
    ==========
    string_date: str
        - ISODate formatted string
    """

    date_obj = None
    try:
        if string_date is None:
            raise Exception("string_date is None")

        if not isinstance(string_date, str):
            raise Exception("string_date is not object of str")

        if "." in string_date and "z" in string_date.lower():
            date_obj = datetime.datetime.strptime(string_date, ISODATE_FORMAT)
        elif "z" in string_date.lower():
            date_obj = datetime.datetime.strptime(string_date, Z_ISODATE_FORMAT)
        else:
            date_obj = datetime.datetime.strptime(
                string_date, SHORT_ISODATE_FORMAT
            ).astimezone(tz=datetime.timezone.utc)
    except Exception as e:
        color_print(
            f"string date is not correctly formatted. error: {str(e)}",
            "red",
        )

    return date_obj


def iso_to_datetime_err(string_date: str):
    res = iso_to_datetime(string_date)
    if res is None:
        raise serializers.ValidationError(detail={"iso_date": ["Invalid ISO date"]})

    return res


def iso_utc_to_persia(string_date: str) -> datetime.datetime | None:
    date = iso_to_datetime(string_date)
    if date is None:
        return date
    return date + datetime.timedelta(hours=3.5)
