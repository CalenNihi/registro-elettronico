from sqlalchemy import select
from app.infrastructure.db.database import SessionLocal
from app.infrastructure.db.model.models import Studente


def crea_studente(nome, cognome, data_nascita):
    with SessionLocal.begin() as session:
        studente = Studente(nome=nome, cognome=cognome, data_nascita=data_nascita)
        session.add(studente)
        session.flush()
        print(studente)
        return studente


def get_studenti():
    with SessionLocal() as session:
        query = select(Studente)
        return session.scalars(query).all()

    studenti = get_studenti()
    for studente in studenti:
        print(studente.id, studente.nome, studente.cognome)


def get_studente_by_id(studente_id):
    with SessionLocal() as session:
        return session.get(Studente, studente_id)


def cerca_studenti(cognome):
    with SessionLocal() as session:
        query = select(Studente).where(Studente.cognome == cognome)
        return session.scalars(query).all()


def modifica_studente(studente_id, nome, cognome):
    with SessionLocal.begin() as session:
        studente = session.get(Studente, studente_id)
        if studente is None:
            return False
        studente.nome = nome
        studente.cognome = cognome
        return True


def elimina_studente(studente_id):
    with SessionLocal.begin() as session:
        studente = session.get(Studente, studente_id)
        if studente is None:
            return False
        session.delete(studente)
        return True
