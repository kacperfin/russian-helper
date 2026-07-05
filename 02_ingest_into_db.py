from pathlib import Path

import pandas as pd

from config import get_sqlite_connection, WORD_TABLE_NAME, WORDS_RAW_CSV_FILE_PATH, TRANSLATION_TABLE_NAME, TRANSLATIONS_RAW_CSV_FILE_PATH

def ingest_words(conn, file_path: Path):
    df = pd.read_csv(file_path, usecols=['id', 'bare', 'accented', 'usage_en', 'usage_de', 'level'])
    df.to_sql(WORD_TABLE_NAME, conn, if_exists='append', index=False)

def ingest_translations(conn, file_path: Path):
    df = pd.read_csv(file_path, usecols=['id', 'word_id', 'tl', 'lang'])
    df.to_sql(TRANSLATION_TABLE_NAME, conn, if_exists='append', index=False)

def main():
    with get_sqlite_connection() as conn:
        ingest_words(conn, WORDS_RAW_CSV_FILE_PATH)
        ingest_translations(conn, TRANSLATIONS_RAW_CSV_FILE_PATH)

if __name__ == '__main__':
    main()