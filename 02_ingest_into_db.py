from pathlib import Path

import pandas as pd

from database import engine
from models import Word, Translation
from config import (
    WORD_TABLE_NAME,
    WORDS_RAW_CSV_FILE_PATH,
    TRANSLATION_TABLE_NAME,
    TRANSLATIONS_RAW_CSV_FILE_PATH
)

def ingest_words(conn, file_path: Path):
    df = pd.read_csv(file_path, usecols=Word.__table__.columns.keys())
    df.to_sql(WORD_TABLE_NAME, conn, if_exists='delete_rows', index=False)

def ingest_translations(conn, file_path: Path):
    df = pd.read_csv(file_path, usecols=Translation.__table__.columns.keys())
    df.to_sql(TRANSLATION_TABLE_NAME, conn, if_exists='delete_rows', index=False)

def main():
    with engine.begin() as conn:
        ingest_words(conn, WORDS_RAW_CSV_FILE_PATH)
        ingest_translations(conn, TRANSLATIONS_RAW_CSV_FILE_PATH)

if __name__ == '__main__':
    main()