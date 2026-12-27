import pytest

from package import benchmark


def test_each_run_gets_new_copy():
    data = [3, 2, 1]
    received = []

    def change_input(items):
        received.append((items, items.copy()))
        items.clear()

    benchmark.measure(change_input, data)

    assert data == [3, 2, 1]
    assert len({id(items) for items, _ in received}) == 5
    assert all(before == data for _, before in received)


def test_minimum_repeats():
    with pytest.raises(ValueError):
        benchmark.measure(len, [], repeats=4)


def test_estimate_order():
    assert benchmark.estimate_order(10, 1.0, 100, 100.0) == pytest.approx(2)


def test_csv_report(tmp_path):
    path = tmp_path / "report.csv"
    rows = benchmark.run(sizes=[20, 10])
    benchmark.save_csv(rows, path)
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    assert lines[0] == "input_type,size,algorithm,time_ms,order"
    assert len(lines) == 21


def test_wrong_size():
    with pytest.raises(ValueError):
        benchmark.run(sizes=[1])
