from config import WORD_TABLE_NAME, TRANSLATION_TABLE_NAME, get_sqlite_connection

sql = f'''
DROP TABLE IF EXISTS {TRANSLATION_TABLE_NAME};
DROP TABLE IF EXISTS {WORD_TABLE_NAME};
'''

def delete_tables(conn, sql):
    conn.executescript(sql)

def main():
    with get_sqlite_connection() as conn:
        delete_tables(conn, sql)

if __name__ == '__main__':
    main()