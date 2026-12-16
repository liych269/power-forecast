def test_toolchain():
    import lightgbm, pandas, xarray

    assert lightgbm.__version__
    assert pandas.__version__
    assert xarray.__version__


