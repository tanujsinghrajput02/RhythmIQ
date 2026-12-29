import dlt

expectations = {
    "rule_1" : "user_id IS NOT NULL"
}
@dlt.expect_all_or_drop(expectations)
@dlt.table(name="dimuser_stg")
def DimUserStg():

    df = spark.readStream.table(
        "rhythmiq_catalog.silver.dimuser"
    )

    return df


dlt.create_streaming_table(name="dimuser")


dlt.create_auto_cdc_flow(
    target="dimuser",
    source="dimuser_stg",
    keys=["user_id"],
    sequence_by="updated_at",
    stored_as_scd_type=2
)