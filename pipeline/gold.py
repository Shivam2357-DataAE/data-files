def save_gold(df, goldpath, logger, deltapath=None):
    logger.info("gold saving started")
    try:
        df.write.mode("overwrite").parquet(deltapath)
        logger.info("gold saving completed")
        logger.info("gold delta saving started")
        if deltapath:
            deltadf = df
            if "Customer ID" in deltadf.columns:
                deltadf = deltadf.withColumnRenamed("Customer ID", "Customer_ID")
            deltadf.write.format("delta").mode("overwrite").save(deltapath)
            logger.info("gold delta saving completed")
    except Exception:
        logger.exception("gold saving failed")
        raise
