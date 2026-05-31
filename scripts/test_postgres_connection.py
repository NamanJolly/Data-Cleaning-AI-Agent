import psycopg2

DB_HOST="localhost"
DB_PORT="5433"
DB_NAME="preprocess_agent"
DB_USER="postgres"
DB_PASSWORD="naman"
#DB_URL=f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

try:
    
    connection = psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT
    )
    cursor = connection.cursor()
    print("Connection to PostgreSQL database successful!")
    
    cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public';")
    tables = cursor.fetchall()
    print("Tables in the database:")
    for table in tables:
        print(table[0])
    
    cursor.close()
    connection.close()
    print("Connection closed.")

except Exception as e:
    print(f"An error occurred: {e}")