from sqlalchemy.exc import SQLAlchemyError
from app.db.database import engine, Base
from app.service.studente_service import crea_studente

def init_db():
    try:
        Base.metadata.create_all(bind=engine)
        print("Database inizializzato correttamente!")
    except SQLAlchemyError as error:
        print("Errore durante l'inizializzazione:", error)
        raise

def prova_CRUD():
    id_studente = crea_studente(
            "Mario", "Rossi", "1990-01-01"
        )
    

if __name__ == "__main__":
    init_db()
    prova_CRUD()
