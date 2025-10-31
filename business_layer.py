import psycopg2

class BusinessLayer:
    """Business layer for IN450 Unit 3 with RBAC support."""

    def __init__(self, host: str, database: str, user: str, password: str):
        """
        Constructor that accepts connection parameters.
        
        Args:
            host: Database server hostname
            database: Database name
            user: Username for authentication
            password: Password for authentication
        """
        self.host = host
        self.database = database
        self.user = user
        self.password = password
        self.conn_string = f"host={host} dbname={database} user={user} password={password}"

    def _connect(self):
        """Create and return a database connection."""
        return psycopg2.connect(self.conn_string)

    def get_count_in450a(self) -> int:
        """Return total rows from in450a table."""
        try:
            with self._connect() as conn, conn.cursor() as cur:
                cur.execute("SELECT COUNT(*) FROM in450a;")
                return cur.fetchone()[0]
        except psycopg2.Error as e:
            raise Exception(f"Database error accessing in450a: {e}")

    def get_names_in450b(self):
        """Return list of (first_name, last_name) tuples from in450b."""
        try:
            with self._connect() as conn, conn.cursor() as cur:
                cur.execute("SELECT first_name, last_name FROM in450b;")
                return cur.fetchall()
        except psycopg2.Error as e:
            raise Exception(f"Database error accessing in450b: {e}")

    def get_count_in450c(self) -> int:
        """Return total rows from in450c table."""
        try:
            with self._connect() as conn, conn.cursor() as cur:
                cur.execute("SELECT COUNT(*) FROM in450c;")
                return cur.fetchone()[0]
        except psycopg2.Error as e:
            raise Exception(f"Database error accessing in450c: {e}")

    def test_connection(self) -> bool:
        """Test if connection credentials are valid."""
        try:
            with self._connect() as conn:
                return True
        except psycopg2.Error:
            return False