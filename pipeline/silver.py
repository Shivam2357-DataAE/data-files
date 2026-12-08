def save_silver(df, silverpath, logger, deltapath=None):
    logger.info("silver saving started")
    try:
        df.write.mode("overwrite").parquet(silverpath)
        logger.info("silver saving completed")

        if deltapath:
            logger.info("silver delta saving started")
            deltadf = df
            if "Customer ID" in deltadf.columns:
                deltadf = deltadf.withColumnRenamed("Customer ID", "Customer_ID")
            deltadf.write.format("delta").mode("overwrite").save(deltapath)
            logger.info("silver delta saving completed")
    except Exception:
        logger.exception("silver saving failed")
        raise
