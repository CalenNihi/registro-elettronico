from sqlalchemy.orm import Session


class UnitOfWork:
    def __init__(self, session: Session):
        self.session = session
        self.session = session
        # self.users = UserRepository(session)
        # self.folders = FolderRepository(session)
        # self.files = FileRepository(session)
        # self.requests = RequestRepository(session)
        # self.settings = SettingRepository(session)
        # self.certified_sources = CertifiedSourceRepository(session)

    def commit(self) -> None:
        self.session.commit()

    def rollback(self) -> None:
        self.session.rollback()
