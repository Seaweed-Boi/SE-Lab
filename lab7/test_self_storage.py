from hypothesis import given, strategies as st
import pytest

from self_storage import parse_rental, duration_average, payable_rent


@given(
    unit=st.text(
        alphabet=st.characters(
            blacklist_characters=":",
            blacklist_categories=("Cs",),
        ),
        min_size=1,
    ),
    months=st.floats(
        allow_nan=False,
        allow_infinity=False,
        width=32,
    ),
)
def test_parse_rental_normalizes_unit_and_parses_months(unit, months):
    result = parse_rental(f"  {unit}  :  {months}  ")

    assert result == (unit.strip().title(), float(months))


@given(
    value=st.one_of(
        st.none(),
        st.integers(),
        st.binary(),
        st.text(min_size=0).filter(
            lambda value: value.count(":") != 1
            or not value.split(":")[0].strip()
            or not value.split(":")[1].strip()
            or _is_not_float(value.split(":")[1].strip())
        ),
    )
)
def test_parse_rental_rejects_invalid_input(value):
    with pytest.raises((TypeError, ValueError)):
        parse_rental(value)


@given(st.lists(st.integers(), min_size=1))
def test_duration_average_returns_floor_average(months):
    months_csv = ",".join(str(month) for month in months)

    assert duration_average(months_csv) == sum(months) // len(months)


@given(
    value=st.one_of(
        st.none(),
        st.integers(),
        st.binary(),
        st.sampled_from(["", ",", "1,", ",1", "1,,2", "one,two"]),
    )
)
def test_duration_average_rejects_invalid_input(value):
    with pytest.raises((TypeError, ValueError)):
        duration_average(value)


@given(
    rent=st.floats(
        min_value=-1_000_000,
        max_value=1_000_000,
        allow_nan=False,
        allow_infinity=False,
        width=32,
    ),
    discount=st.floats(
        min_value=-1_000_000,
        max_value=1_000_000,
        allow_nan=False,
        allow_infinity=False,
        width=32,
    ),
)
def test_payable_rent_applies_tax_discount_and_floor(rent, discount):
    result = payable_rent(f"  {rent}  |  {discount}  ")
    expected = max(rent * 1.18 - discount, 0)

    assert result == expected


@given(
    value=st.one_of(
        st.none(),
        st.integers(),
        st.binary(),
        st.sampled_from(["", "|", "100", "100|", "|10", "1|2|3", "rent|discount"]),
    )
)
def test_payable_rent_rejects_invalid_input(value):
    with pytest.raises((TypeError, ValueError)):
        payable_rent(value)


@given(
    value=st.sampled_from(
        [
            "unit:1e309",
            "unit:nan",
            "unit:inf",
            "unit:-inf",
        ]
    )
)
def test_parse_rental_rejects_non_finite_months(value):
    with pytest.raises((TypeError, ValueError)):
        parse_rental(value)


@given(
    value=st.sampled_from(
        [
            "nan|1",
            "inf|1",
            "1|nan",
            "1|inf",
            "1e309|1",
        ]
    )
)
def test_payable_rent_rejects_non_finite_values(value):
    with pytest.raises((TypeError, ValueError)):
        payable_rent(value)


def _is_not_float(value):
    try:
        float(value)
    except (TypeError, ValueError):
        return True
    return False
