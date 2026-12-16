import cdsapi

c = cdsapi.Client()

c.retrieve(
    "reanalysis-era5-single-levels",
    {
        "product_type": ["reanalysis"],
        "variable": ["2m_temperature"],
        "year": ["2024"],
        "month": ["01"],
        "day": ["01"],
        "time": ["00:00", "06:00", "12:00", "18:00"],
        "area": [-44, 122, -10, 154],
        "format": "netcdf",
    },
    "data/raw/test_era5_t2m.nc",
)

print("download finish!")
