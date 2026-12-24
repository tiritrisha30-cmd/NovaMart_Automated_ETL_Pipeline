             SOURCE DATA
                  |
        +---------+---------+
        |                   |
     BATCH 1             BATCH 2
        |                   |
        +---------+---------+
                  |
                  v
          DATA EXTRACTION
                  |
                  v
           STAGING TABLE
                  |
                  v
          DATA VALIDATION
                  |
        +---------+---------+
        |                   |
        v                   v
   VALID RECORDS       INVALID RECORDS
        |                   |
        v                   v
 DATA TRANSFORMATION   REJECTED RECORDS
        |
        v
  DUPLICATE CHECK
        |
        v
  REFERENCE VALIDATION
        |
        v
  SALES CALCULATIONS
        |
        v
    MYSQL DATABASE
        |
        v
 POST-LOAD VERIFICATION
        |
        v
    SQL ANALYSIS







    
