from google.cloud import bigquery

def get_runs(): 

    # 1. connect to database project
    client = bigquery.Client(project="under-the-weather-519405")

    # 2. SQL that tests and pulls the data from the table
    sql = """
    SELECT *
    FROM `under-the-weather-519405.strava_data.activities`
    WHERE distance_meters BETWEEN 1609 AND 16090 AND activity_type = 'Run'
    """

    # 3. send it, and get the result back as a table
    df = client.query(sql).to_dataframe()

    # 4. show it
    #print(df)

    return df


if __name__ == "__main__":
    print(get_runs())