import pytest

from src.aeroplanes import Aeroplane


def test_init_aeroplane_object_success() -> None:
    aeroplane = Aeroplane("SWR438A", "USA", 4000.0, 200.0)
    assert aeroplane.callsign == "SWR438A"
    assert aeroplane.country == "USA"
    assert aeroplane.high_m == 4000.0
    assert aeroplane.speed == 200.0


def test_bad_speed_raise_error() -> None:
    with pytest.raises(TypeError):
        Aeroplane("SWR438A", "USA", 4000, "очень быстро")  # type: ignore


#
def test_none_args_aeroplane_returns_zero() -> None:
    aeroplane = Aeroplane("SWR438A", "USA", None, None)  # type: ignore
    assert aeroplane.high_m == 0.0
    assert aeroplane.speed == 0.0


def test_bad_high_m_raise_error() -> None:
    with pytest.raises(TypeError):
        Aeroplane("SWR438A", "USA", "200.0", 200.0)  # type: ignore


def test_bad_country_raise_error() -> None:
    with pytest.raises(TypeError):
        Aeroplane("SWR438A", 123, 20.0, 200.0)  # type: ignore


def test_bad_callsign_set_unknown() -> None:
    aeroplane = Aeroplane("", "russia", 20.0, 200.0)
    assert aeroplane.callsign == "Неизвестно"


def test_equal_speed_success() -> None:
    aeroplane_1 = Aeroplane("SWR438A", "USA", 4000.0, 200.0)
    aeroplane_2 = Aeroplane("SWR438A", "USA", 4000.0, 200.0)

    assert aeroplane_1.equal_speed(aeroplane_2) is True


def test_equal_speed_diff_class_raise_error() -> None:
    aeroplane_1 = Aeroplane("SWR438A", "USA", 4000.0, 200.0)
    num = 10

    with pytest.raises(TypeError):
        aeroplane_1.equal_speed(num)


def test_best_speed_success() -> None:
    aeroplane_1 = Aeroplane("SWR438A", "USA", 4000.0, 210.0)
    aeroplane_2 = Aeroplane("SWR438A", "USA", 4000.0, 200.0)

    assert aeroplane_1.best_speed(aeroplane_2) is True


def test_best_speed_diff_class_raise_typeerror() -> None:
    aeroplane_1 = Aeroplane("SWR438A", "USA", 4000.0, 210.0)
    string = "mumu"

    with pytest.raises(TypeError):
        aeroplane_1.best_speed(string)


def test_equal_high_m_success() -> None:
    aeroplane_1 = Aeroplane("SWR438A", "USA", 4000.0, 200.0)
    aeroplane_2 = Aeroplane("SWR438A", "USA", 4000.0, 200.0)

    assert aeroplane_1.equal_high_m(aeroplane_2) is True


def test_equal_high_m_diff_class_raise_error() -> None:
    aeroplane_1 = Aeroplane("SWR438A", "USA", 4000.0, 200.0)
    num = 10

    with pytest.raises(TypeError):
        aeroplane_1.equal_high_m(num)


def test_best_high_m_success() -> None:
    aeroplane_1 = Aeroplane("SWR438A", "USA", 4200.0, 200.0)
    aeroplane_2 = Aeroplane("SWR438A", "USA", 4000.0, 200.0)

    assert aeroplane_1.best_high_m(aeroplane_2) is True


def test_best_high_m_diff_class_raise_typeerror() -> None:
    aeroplane_1 = Aeroplane("SWR438A", "USA", 4000.0, 210.0)
    string = "mumu"

    with pytest.raises(TypeError):
        aeroplane_1.best_high_m(string)


def test_cast_to_object_list_success(get_info_plane) -> None:
    planes = Aeroplane.cast_to_object_list(get_info_plane)
    assert isinstance(planes[0], Aeroplane)

    assert planes[0].callsign == "MBU9AG  "
    assert planes[0].country == "Estonia"


def test_aeroplane_negative_height_returns_zero() -> None:
    aeroplane_1 = Aeroplane("SWR438A", "USA", -4200.0, 200.0)
    assert aeroplane_1.high_m == 0.0
