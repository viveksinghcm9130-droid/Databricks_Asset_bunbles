import dlt

@dlt.table
def table_columns():
   df=spark.range(10)
   return df