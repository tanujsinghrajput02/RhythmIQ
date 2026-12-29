import dlt

@dlt.table(name="factstream_stg")
def DimUserStg():

    df = spark.readStream.table(
        "rhythmiq_catalog.silver.factstream"
    )

    return df


dlt.create_streaming_table(name="factstream")


dlt.create_auto_cdc_flow(
    target="factstream",
    source="factstream_stg",
    keys=["stream_id"],
    sequence_by="stream_timestamp",
    stored_as_scd_type=1
)