
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.infrastructure.listeners import listeners


SessionFactory = None

def init_db(database_url: str, echo: bool = False):
    global SessionFactory
    print("database_url arg (raw):", repr(database_url), type(database_url))
    #print("psycopg module file:", psycopg2.__file__)
    #print("psycopg __version__:", getattr(psycopg2, "__version__", None))
    if database_url is None:
        raise RuntimeError("DATABASE_URL is None")

    database_url = str(database_url).strip()   # <--- IMPORTANTISSIMO
    if not database_url:
        raise RuntimeError("DATABASE_URL is empty after str().strip()")
    
    #print("init_db called from:\n", "".join(traceback.format_stack(limit=6)))
    engine = create_engine(database_url, echo=echo, pool_pre_ping=True)
    SessionFactory = sessionmaker(bind=engine)
    
    listeners.register_listeners(SessionFactory)
    return engine
