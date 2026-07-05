from config import WORD_TABLE_NAME, TRANSLATION_TABLE_NAME, get_sqlite_connection

schema = f'''
CREATE TABLE IF NOT EXISTS {WORD_TABLE_NAME} (
    id INT PRIMARY KEY,
    bare VARCHAR,
    accented VARCHAR,
    usage_en VARCHAR,
    usage_de VARCHAR,
    level CHAR(2)
);

CREATE TABLE IF NOT EXISTS {TRANSLATION_TABLE_NAME} (
    id INT PRIMARY KEY,
    word_id INT,
    tl VARCHAR,
    lang CHAR(2),
    FOREIGN KEY(word_id) REFERENCES {WORD_TABLE_NAME}(id)
);

CREATE INDEX idx_{WORD_TABLE_NAME}_bare ON {WORD_TABLE_NAME}(bare);
CREATE INDEX idx_{TRANSLATION_TABLE_NAME}_word_id ON {TRANSLATION_TABLE_NAME}(word_id);
'''

def create_schema(conn, schema):
    conn.executescript(schema)

def main():
    with get_sqlite_connection() as conn:
        create_schema(conn, schema)

if __name__ == '__main__':
    main()