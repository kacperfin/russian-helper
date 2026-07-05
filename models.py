from sqlalchemy import ForeignKey, CHAR
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

from config import WORD_TABLE_NAME, TRANSLATION_TABLE_NAME

class Base(DeclarativeBase):
    pass

class Word(Base):
    __tablename__ = WORD_TABLE_NAME

    id: Mapped[int] = mapped_column(primary_key=True)
    bare: Mapped[str] = mapped_column(index=True)
    accented: Mapped[str]
    usage_en: Mapped[str | None]
    usage_de: Mapped[str | None]
    level: Mapped[str | None] = mapped_column(CHAR(2))

    translations: Mapped[list['Translation']] = relationship(
        'Translation', back_populates='word'
    )

class Translation(Base):
    __tablename__ = TRANSLATION_TABLE_NAME

    id: Mapped[int] = mapped_column(primary_key=True)
    word_id: Mapped[int] = mapped_column(ForeignKey(f'{WORD_TABLE_NAME}.id'), index=True)
    tl: Mapped[str | None]
    lang: Mapped[str] = mapped_column(CHAR(2))

    word: Mapped['Word'] = relationship(
        'Word', back_populates='translations'
    )