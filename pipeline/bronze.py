
def save_bronze(df, bronzepath, logger, deltapath=None):
    logger.info(" bronze saving started")

    try:

        df.write.mode("overwrite").parquet(bronzepath)
        logger.info("bronze saving completed")
        logger.info("bronze delta saving started")
        if deltapath:
            deltadf = df

        if "Customer ID" in deltadf.columns:
                deltadf=deltadf.withColumnRenamed(
                    "Customer ID","Customer_ID")
        deltadf.write.format("delta").mode("overwrite").save(deltapath)
        logger.info("bronze delta saving completed")

    except  Exception:
        logger.exception("bronze saving failed")
        raise
