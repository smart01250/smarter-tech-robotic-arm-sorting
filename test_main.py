from main import sort


def test_sort():
    assert sort(10, 10, 10, 5) == "STANDARD"
    assert sort(200, 10, 10, 5) == "SPECIAL"
    assert sort(10, 10, 10, 25) == "SPECIAL"
    assert sort(200, 200, 200, 25) == "REJECTED"


def test_boundary_volume_equal_one_million_is_bulky():
    assert sort(100, 100, 100, 5) == "SPECIAL"


def test_boundary_dimension_equal_150_is_bulky():
    assert sort(150, 10, 10, 5) == "SPECIAL"


def test_boundary_mass_equal_20_is_heavy():
    assert sort(10, 10, 10, 20) == "SPECIAL"


def test_boundary_bulky_and_heavy_is_rejected():
    assert sort(100, 100, 100, 20) == "REJECTED"


def test_just_below_thresholds_is_standard():
    assert sort(149, 149, 45, 19.9) == "STANDARD"


if __name__ == "__main__":
    test_sort()
    test_boundary_volume_equal_one_million_is_bulky()
    test_boundary_dimension_equal_150_is_bulky()
    test_boundary_mass_equal_20_is_heavy()
    test_boundary_bulky_and_heavy_is_rejected()
    test_just_below_thresholds_is_standard()
    print("All tests passed!")
