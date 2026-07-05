import os
from pathlib import Path
import sqlite3

from dotenv import load_dotenv

load_dotenv()

WORD_TABLE_NAME = os.getenv('WORD_TABLE_NAME', 'word')
TRANSLATION_TABLE_NAME = os.getenv('TRANSLATION_TABLE_NAME', 'translation')

SQLITE_FILE_PATH = Path(os.getenv('SQLITE_FILE_PATH', 'openrussian.db'))

RAW_DB_FILES_PATH = Path(os.getenv('RAW_DB_FILES_PATH', 'raw_db_files'))

WORDS_RAW_CSV_FILE_PATH = RAW_DB_FILES_PATH / os.getenv('WORDS_RAW_CSV_FILE_NAME', 'openrussian_public - words.csv')
TRANSLATIONS_RAW_CSV_FILE_PATH = RAW_DB_FILES_PATH / os.getenv('TRANSLATIONS_RAW_CSV_FILE_NAME', 'openrussian_public - translations.csv')

def get_sqlite_connection():
    return sqlite3.connect(SQLITE_FILE_PATH)