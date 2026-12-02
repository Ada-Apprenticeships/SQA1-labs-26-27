from app.booking_rules import booking_error, places_remaining


def test_places_remaining():
    # Capacity 10, with bookings of 2 and 3 places: 5 should be left
    assert places_remaining(10, [2, 3]) == 5


def test_valid_booking_has_no_error():
    # Capacity 10, no bookings yet: booking 2 places should be allowed (no error)
    assert booking_error(10, [], 2) is None


def test_full_event_is_rejected():
    # Capacity 5, already full with one booking of 5: booking 1 more should be rejected
    assert booking_error(5, [5], 1) is not None


def test_party_size_of_one_is_allowed():
    assert booking_error(10, [], 1) is None


def test_zero_places_is_rejected_with_message():
    # Boundary: 0 is the largest value below the minimum of 1
    assert booking_error(10, [], 0) == "Please book at least one place."


def test_party_of_max_size_is_allowed():
    # Boundary: exactly the maximum (4) is allowed
    assert booking_error(10, [], 4) is None


def test_party_over_max_is_rejected_with_message():
    # Boundary: one above the maximum is rejected, with the exact message
    assert booking_error(10, [], 5) == "You can book at most 4 places."


def test_custom_max_party_is_respected():
    # max_party is a parameter, so test a non-default value too
    assert booking_error(10, [], 3, max_party=2) == "You can book at most 2 places."


def test_booking_that_exactly_fills_event_is_allowed():
    # Boundary: capacity 5 with 3 booked leaves 2, so booking 2 is allowed
    assert booking_error(5, [3], 2) is None


def test_booking_one_over_remaining_is_rejected_with_message():
    # Boundary: capacity 5 with 3 booked leaves 2, so booking 3 is rejected
    assert booking_error(5, [3], 3) == "Sorry, there are not enough places left."
