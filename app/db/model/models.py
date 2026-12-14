from typing import List
from sqlalchemy import Date, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import date
from app.db.database import Base

class Studente(Base):
    __tablename__ = "studenti"
    
    id : Mapped[int] = mapped_column(primary_key=True)
    nome : Mapped[str] = mapped_column(String(30), nullable=False)
    cognome : Mapped[str] = mapped_column(String(50), nullable=False)
    data_nascita: Mapped[date] = mapped_column(Date, nullable=False)

    valutazioni: Mapped[List["Valutazione"]] = relationship(
        back_populates="studente", 
        cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return (
            f"Studente(id={self.id!r}, nome={self.nome!r}, "
            f"cognome={self.cognome!r}, data_nascita={self.data_nascita!r})"
        )

class Materia(Base):
    __tablename__ = "materie"
    
    id : Mapped[int] = mapped_column(primary_key=True)
    nome : Mapped[str] = mapped_column(String(30), nullable=False)

    valutazioni: Mapped[List["Valutazione"]] = relationship(
        back_populates="materia", 
        cascade="all, delete-orphan"
    )
    
    def __repr__(self) -> str:
        return (f"Materia(id={self.id!r}, nome={self.nome!r})")

class Valutazione(Base):
    __tablename__ = "valutazioni"
    
    id : Mapped[int] = mapped_column(primary_key=True)
    voto : Mapped[float] = mapped_column(nullable=False)
    data: Mapped[date] = mapped_column(Date, nullable=False)
    tipo : Mapped[str] = mapped_column(String(30), nullable=False)

    studente_id: Mapped[int] = mapped_column(
        ForeignKey("studenti.id", ondelete="CASCADE"),
        nullable=False,
    )
    
    materia_id: Mapped[int] = mapped_column(
        ForeignKey("materie.id", ondelete="CASCADE"),
        nullable=False,
    )

    studente: Mapped["Studente"] = relationship("Studente", back_populates="valutazioni")
    materia: Mapped["Materia"] = relationship("Materia", back_populates="valutazioni")
    
    def __repr__(self) -> str:
        return (
            f"Valutazione(id={self.id!r}, voto={self.voto!r}, "
            f"data={self.data!r}, tipo={self.tipo!r}, "
            f"studente_id={self.studente_id!r}, materia_id={self.materia_id!r})"
        )

