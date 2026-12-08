
def read_csv_data(spark,rawpath,logger):

    logger.info("csv ingestion started")
    try:
        df = spark.read.csv(
             rawpath,
                       header=True,
                       inferSchema=True )
        logger.info("csv ingestion completed")
        return df


    except Exception as e:

     logger.exception("csv ingestion failed")
    raise
