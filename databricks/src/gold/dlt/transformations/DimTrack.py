import dlt
from pyspark.sql.functions import col


@dlt.table(name="dimtrack_stg")
def DimTrackStg():

    df = spark.readStream\
        .option("readChangeFeed", "true")\
        .table("rhythmiq_catalog.silver.dimtrack")

    df = df.filter(
        col("_change_type").isin("insert", "update_postimage")
    )

    df = df.drop(
        "_change_type",
        "_commit_version",
        "_commit_timestamp"
    )

    return df


dlt.create_streaming_table(name="dimtrack")


dlt.create_auto_cdc_flow(
    target="dimtrack",
    source="dimtrack_stg",
    keys=["track_id"],
    sequence_by="updated_at",
    stored_as_scd_type=2
)