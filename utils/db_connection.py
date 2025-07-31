from sqlalchemy import create_engine

def get_engine():
    # Replace values with your actual DB details if different
    user = "postgres"
    password = "system"
    host = "localhost"
    port = "5432"
    database = "postgres"

    db_url = f"postgresql://{user}:{password}@{host}:{port}/{database}"
    return create_engine(db_url)
