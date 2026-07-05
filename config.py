import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

# Schema

WORD_TABLE_NAME = os.getenv('WORD_TABLE_NAME', 'word')
TRANSLATION_TABLE_NAME = os.getenv('TRANSLATION_TABLE_NAME', 'translation')

# Database

DATABASE_URL = os.getenv('DATABASE_URL', f'sqlite:///openrussian.db')

# Files

RAW_DB_FILES_PATH = Path(os.getenv('RAW_DB_FILES_PATH', 'raw_db_files'))

WORDS_RAW_CSV_FILE_PATH = RAW_DB_FILES_PATH / os.getenv('WORDS_RAW_CSV_FILE_NAME', 'openrussian_public - words.csv')
TRANSLATIONS_RAW_CSV_FILE_PATH = RAW_DB_FILES_PATH / os.getenv('TRANSLATIONS_RAW_CSV_FILE_NAME', 'openrussian_public - translations.csv')