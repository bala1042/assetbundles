import dlt

@dlt.table
def deptransformed():
  return spark.range(10)